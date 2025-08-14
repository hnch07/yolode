"""
目标检测路由
"""
import base64
import json
import cv2
import numpy as np
import asyncio
from datetime import datetime
from fastapi import APIRouter, UploadFile, File, WebSocket, WebSocketDisconnect
from fastapi.responses import JSONResponse
from PIL import Image
import io

from core.models import StandardResponse, success_response, error_response
from core.config import StatusCode, Messages
from core.utils import validate_image_file, process_image_from_bytes
from api.services.detection import detection_service
from core.config import CAMERA_URL

router = APIRouter(prefix="/api/v1", tags=["目标检测"])


@router.post("/detect", response_model=StandardResponse)
async def detect_objects(file: UploadFile = File(...)):
    """
    目标检测接口
    
    Args:
        file: 上传的图片文件
        
    Returns:
        StandardResponse: 包含code, message, data的标准响应
    """
    try:
        # 检查模型是否加载
        if not detection_service.is_model_loaded():
            return JSONResponse(
                status_code=StatusCode.MODEL_NOT_LOADED,
                content=error_response(StatusCode.MODEL_NOT_LOADED, Messages.MODEL_LOAD_ERROR)
            )

        # 验证文件
        is_valid, error_msg = validate_image_file(file)
        if not is_valid:
            return JSONResponse(
                status_code=StatusCode.BAD_REQUEST,
                content=error_response(StatusCode.BAD_REQUEST, error_msg)
            )

        # 读取图片内容
        contents = await file.read()
        
        # 处理图片
        image, error_msg = process_image_from_bytes(contents)
        if not image:
            return JSONResponse(
                status_code=StatusCode.BAD_REQUEST,
                content=error_response(StatusCode.BAD_REQUEST, error_msg)
            )

        # 执行检测
        detection_result = detection_service.detect_objects(image)
        
        # 构造响应数据
        response_data = {
            **detection_result,
            "image_info": {
                "filename": file.filename,
                "content_type": file.content_type,
                "size": {
                    "width": image.width,
                    "height": image.height
                }
            }
        }

        message = f"{Messages.DETECTION_COMPLETE}，共发现 {detection_result['total_count']} 个目标"
        return success_response(message, response_data)

    except Exception as e:
        return JSONResponse(
            status_code=StatusCode.INTERNAL_ERROR,
            content=error_response(
                StatusCode.INTERNAL_ERROR, 
                f"{Messages.SERVER_ERROR}: {str(e)}"
            )
        )



@router.websocket("/ws/realtime-detect")
async def websocket_realtime_detect(websocket: WebSocket):
    """
    连接网络摄像头，进行实时目标检测，并将结果通过WebSocket推送给客户端。
    """
    await websocket.accept()
    
    cap = cv2.VideoCapture(CAMERA_URL)
    if not cap.isOpened():
        print("错误：无法打开摄像头")
        await websocket.close(code=1011, reason="Could not open camera")
        return
    
    frame_count = 0
    
    try:
        while True:
            success, frame = cap.read()
            if not success:
                await asyncio.sleep(0.1)
                continue
            
            frame_count += 1
            
            # 检查模型是否加载
            if not detection_service.is_model_loaded():
                ret, buffer = cv2.imencode('.jpg', frame, [cv2.IMWRITE_JPEG_QUALITY, 70])
                if ret:
                    await websocket.send_json({
                        "type": "error",
                        "message": "模型未加载",
                        "frame_count": frame_count,
                        "image": base64.b64encode(buffer).decode('utf-8')
                    })
                await asyncio.sleep(0.03)
                continue
            
            # 转换为PIL Image进行检测
            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            pil_image = Image.fromarray(frame_rgb)
            
            # 执行检测
            detection_result = detection_service.detect_objects(pil_image)
            
            # 在原图上绘制检测框
            annotated_frame = frame.copy()
            for detection in detection_result['detections']:
                x1, y1, x2, y2 = map(int, detection['box'])
                label = f"{detection['class_name']} {detection['confidence']:.2f}"
                
                cv2.rectangle(annotated_frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                
                (label_width, label_height), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
                cv2.rectangle(annotated_frame, (x1, y1 - label_height - 10), 
                             (x1 + label_width, y1), (0, 255, 0), -1)
                cv2.putText(annotated_frame, label, (x1, y1 - 5), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
            
            # 编码标注后的图像为 JPEG Base64
            ret, buffer = cv2.imencode('.jpg', annotated_frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
            if not ret:
                continue
                
            annotated_image_b64 = base64.b64encode(buffer).decode('utf-8')
            
            # 准备响应数据
            response_data = {
                "type": "detection_result",
                "timestamp": datetime.now().isoformat(),
                "frame_count": frame_count,
                "annotated_image": annotated_image_b64,
                "detections": detection_result['detections'],
                "total_count": detection_result['total_count'],
                "processing_time": detection_result['processing_time'],
                "frame_size": {"width": frame.shape[1], "height": frame.shape[0]}
            }
            
            # 发送结果给客户端
            await websocket.send_json(response_data)
            
            # 控制帧率
            await asyncio.sleep(0.03)

    except WebSocketDisconnect:
        print(f"客户端断开连接。总处理帧数: {frame_count}")
    except Exception as e:
        print(f"发生错误: {e}")
    finally:
        cap.release()
        print("摄像头资源已释放")