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


class VideoStreamProcessor:
    """视频流处理器"""
    def __init__(self):
        self.frame_buffer = []
        self.frame_rate = 30  # 目标帧率
        self.last_process_time = 0
        self.skip_frames = 2  # 每隔几帧处理一次，提高性能
        self.current_frame_count = 0

    def add_frame(self, frame_data: bytes) -> bool:
        """
        添加帧到缓冲区，模拟 cap.read() 的行为
        
        Args:
            frame_data: 帧数据字节流
            
        Returns:
            bool: 是否成功添加帧
        """
        try:
            # 解码图像数据
            nparr = np.frombuffer(frame_data, np.uint8)
            frame = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
            
            if frame is None:
                return False
                
            self.frame_buffer.append(frame)
            # 保持缓冲区大小，避免内存溢出
            if len(self.frame_buffer) > 10:
                self.frame_buffer.pop(0)
            
            return True
        except Exception as e:
            print(f"帧添加失败: {e}")
            return False

    def read(self):
        """
        读取帧，类似 cv2.VideoCapture.read()
        
        Returns:
            tuple: (ret, frame) - ret为是否成功，frame为图像数据
        """
        if not self.frame_buffer:
            return False, None
        
        self.current_frame_count += 1
        
        # 跳帧处理，提高性能
        if self.current_frame_count % (self.skip_frames + 1) != 0:
            frame = self.frame_buffer[-1]  # 获取最新帧但不处理
            return True, None  # 返回True但frame为None表示跳帧
        
        # 获取最新帧进行处理
        frame = self.frame_buffer[-1]
        return True, frame


@router.websocket("/ws/realtime-detect")
async def websocket_realtime_detect(websocket: WebSocket):
    """
    实时视频流检测WebSocket接口
    
    接收连续视频流数据，进行分帧处理和目标检测
    支持类似 cap.read() 的帧处理逻辑
    """
    await websocket.accept()
    
    # 创建视频流处理器
    video_processor = VideoStreamProcessor()
    frame_count = 0
    
    try:
        await websocket.send_text(json.dumps({
            "type": "connection",
            "status": "connected",
            "message": "视频流连接已建立，准备接收数据"
        }))
        
        while True:
            try:
                # 接收数据 - 支持二进制和文本格式
                message = await websocket.receive()
                
                if message.get("type") == "websocket.disconnect":
                    break
                
                frame_data = None
                if "bytes" in message:
                    # 直接接收二进制数据（更高效）
                    frame_data = message["bytes"]
                elif "text" in message:
                    # JSON格式数据
                    try:
                        json_data = json.loads(message["text"])
                        if "image" in json_data:
                            frame_data = base64.b64decode(json_data["image"])
                        elif "action" in json_data:
                            # 处理控制命令
                            if json_data["action"] == "ping":
                                await websocket.send_text(json.dumps({
                                    "type": "pong",
                                    "timestamp": datetime.now().isoformat()
                                }))
                                continue
                    except json.JSONDecodeError:
                        continue
                
                if frame_data is None:
                    continue
                
                frame_count += 1
                
                # 添加帧到处理器
                if not video_processor.add_frame(frame_data):
                    await websocket.send_text(json.dumps({
                        "type": "error",
                        "error": "Invalid frame data",
                        "frame_count": frame_count
                    }))
                    continue
                
                # 读取帧进行处理 - 类似 cap.read()
                ret, frame = video_processor.read()
                if not ret:
                    await websocket.send_text(json.dumps({
                        "type": "error", 
                        "error": "无法读取摄像头帧",
                        "frame_count": frame_count
                    }))
                    continue
                
                # 跳帧情况，不进行检测
                if frame is None:
                    continue
                
                # 检查模型是否加载
                if not detection_service.is_model_loaded():
                    await websocket.send_text(json.dumps({
                        "type": "error",
                        "error": "Model not loaded",
                        "frame_count": frame_count
                    }))
                    continue
                
                # 转换为PIL Image进行检测
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                pil_image = Image.fromarray(frame_rgb)
                
                # 执行检测
                detection_result = detection_service.detect_objects(pil_image)
                
                # 在原图上绘制检测框
                annotated_frame = frame.copy()
                for detection in detection_result['detections']:
                    x1, y1, x2, y2 = detection['bbox']
                    label = f"{detection['class_name']} {detection['confidence']:.2f}"
                    
                    # 绘制边界框
                    cv2.rectangle(annotated_frame, (int(x1), int(y1)), (int(x2), int(y2)), (0, 255, 0), 2)
                    
                    # 绘制标签背景
                    (label_width, label_height), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.6, 2)
                    cv2.rectangle(annotated_frame, (int(x1), int(y1) - label_height - 10), 
                                 (int(x1) + label_width, int(y1)), (0, 255, 0), -1)
                    
                    # 绘制标签文本
                    cv2.putText(annotated_frame, label, (int(x1), int(y1) - 5), 
                               cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
                
                # 编码标注后的图像
                _, buffer = cv2.imencode('.jpg', annotated_frame, [cv2.IMWRITE_JPEG_QUALITY, 80])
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
                    "frame_size": {
                        "width": frame.shape[1],
                        "height": frame.shape[0]
                    }
                }
                
                await websocket.send_text(json.dumps(response_data))
                
            except asyncio.TimeoutError:
                continue
            except Exception as e:
                print(f"处理帧时发生错误: {str(e)}")
                await websocket.send_text(json.dumps({
                    "type": "error",
                    "error": f"Frame processing error: {str(e)}",
                    "frame_count": frame_count
                }))
                continue
                
    except WebSocketDisconnect:
        print(f"WebSocket连接已断开，总处理帧数: {frame_count}")
    except Exception as e:
        print(f"WebSocket错误: {str(e)}")
        try:
            await websocket.send_text(json.dumps({
                "type": "error",
                "error": f"Server error: {str(e)}",
                "frame_count": frame_count
            }))
        except:
            pass