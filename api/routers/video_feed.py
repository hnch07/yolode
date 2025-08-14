"""
健康检查路由
"""

# api/routes/camera.py
import cv2
import asyncio
from fastapi import APIRouter
from fastapi.responses import StreamingResponse
from fastapi import WebSocket, WebSocketDisconnect
# 从 services 导入我们的业务逻辑服务实例
from core.config import CAMERA_URL
# from api.services.video_feed import camera_service

# 创建一个路由器，和你原来的代码结构保持一致
router = APIRouter(prefix="/api/v1", tags=["Camera"])

@router.websocket("/ws/video")
async def websocket_video_feed(websocket: WebSocket):
    await websocket.accept()
    cap = cv2.VideoCapture(CAMERA_URL)
    if not cap.isOpened():
        print("错误：无法打开视频流")
        await websocket.close(code=1011, reason="Could not open video stream")
        return

    try:
        while True:
            success, frame = cap.read()
            if not success:
                await asyncio.sleep(0.1) # 等待一下再继续
                continue

            ret, buffer = cv2.imencode('.jpg', frame, [int(cv2.IMWRITE_JPEG_QUALITY), 70]) # 降低画质以减少带宽
            if not ret:
                continue

            await websocket.send_bytes(buffer.tobytes())
            await asyncio.sleep(0.03) # 控制帧率，大约 30fps

    except WebSocketDisconnect:
        print("客户端断开连接")
    except Exception as e:
        print(f"发生错误: {e}")
    finally:
        cap.release()
        print("视频流已关闭，资源已释放")