"""
响应模型和工具函数
"""
from typing import Any, Optional, List
from pydantic import BaseModel

class StandardResponse(BaseModel):
    """统一的API响应格式"""
    code: int
    message: str
    data: Optional[Any] = None

class Detection(BaseModel):
    """检测结果模型"""
    class_name: str
    confidence: float
    box: List[float]

class ImageInfo(BaseModel):
    """图片信息模型"""
    filename: Optional[str]
    content_type: Optional[str]
    size: dict

class DetectionResponse(BaseModel):
    """检测结果响应模型"""
    detections: List[Detection]
    total_count: int
    image_info: ImageInfo

def create_response(code: int, message: str, data: Any = None) -> dict:
    """创建标准响应格式"""
    return {
        "code": code,
        "message": message,
        "data": data
    }

def success_response(message: str = "操作成功", data: Any = None) -> dict:
    """创建成功响应"""
    return create_response(200, message, data)

def error_response(code: int, message: str) -> dict:
    """创建错误响应"""
    return create_response(code, message, None)