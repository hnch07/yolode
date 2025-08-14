"""
配置文件
"""
import os
from pathlib import Path

# 基础配置
BASE_DIR = Path(__file__).parent
MODEL_DIR = BASE_DIR / "../models"
MODEL_PATH = MODEL_DIR / "yolov11n.pt"
CAMERA_URL = 'rtsp://admin:Bb331929@10.0.0.62:554/Streaming/Channels/101'
# API配置
API_TITLE = "YOLOv11n Object Detection API"
API_DESCRIPTION = "上传图片，使用YOLOv11n模型进行目标检测"
API_VERSION = "1.0.0"

# 文件上传限制
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".webp"}
ALLOWED_MIME_TYPES = {"image/jpeg", "image/png", "image/bmp", "image/tiff", "image/webp"}

# 检测配置
CONFIDENCE_DECIMALS = 4
COORDINATE_DECIMALS = 2

# 状态码
class StatusCode:
    SUCCESS = 200
    BAD_REQUEST = 400
    INTERNAL_ERROR = 500
    MODEL_NOT_LOADED = 503

# 响应消息
class Messages:
    SUCCESS = "操作成功"
    WELCOME = "欢迎使用 YOLOv11n API！"
    HEALTH_OK = "服务运行正常"
    MODEL_LOAD_ERROR = "模型未能加载，无法进行检测"
    INVALID_FILE_TYPE = "上传的文件必须是图片类型"
    FILE_TOO_LARGE = f"图片文件大小不能超过{MAX_FILE_SIZE // (1024*1024)}MB"
    IMAGE_READ_ERROR = "无法读取图片文件"
    DETECTION_COMPLETE = "检测完成"
    HEALTH_CHECK_ERROR = "健康检查失败"
    SERVER_ERROR = "服务器内部错误"