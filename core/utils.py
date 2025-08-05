"""
工具函数
"""
import io
from PIL import Image
from fastapi import UploadFile
from typing import Optional, Tuple
from core.config import ALLOWED_MIME_TYPES, MAX_FILE_SIZE

def validate_image_file(file: UploadFile) -> Tuple[bool, Optional[str]]:
    """
    验证上传的图片文件
    
    Args:
        file: 上传的文件
        
    Returns:
        (is_valid, error_message)
    """
    # 检查文件类型
    if not file.content_type or file.content_type not in ALLOWED_MIME_TYPES:
        return False, "上传的文件必须是图片类型 (如: image/jpeg, image/png)"
    
    # 检查文件大小
    if file.size and file.size > MAX_FILE_SIZE:
        return False, f"图片文件大小不能超过{MAX_FILE_SIZE // (1024*1024)}MB"
    
    return True, None

def process_image_from_bytes(content: bytes) -> Tuple[Optional[Image.Image], Optional[str]]:
    """
    从字节数据处理图片
    
    Args:
        content: 图片字节数据
        
    Returns:
        (image, error_message)
    """
    try:
        # 创建图片对象
        image = Image.open(io.BytesIO(content))
        # 验证图片格式
        image.verify()
        # 重新打开图片用于处理
        image = Image.open(io.BytesIO(content))
        return image, None
    except Exception as e:
        return None, f"无法读取图片文件: {str(e)}"

def format_detection_result(box, result) -> dict:
    """
    格式化单个检测结果
    
    Args:
        box: YOLO检测框对象
        result: YOLO结果对象
        
    Returns:
        格式化后的检测结果
    """
    from core.config import CONFIDENCE_DECIMALS, COORDINATE_DECIMALS
    
    coords = box.xyxy[0].tolist()
    confidence = box.conf[0].item()
    class_id = int(box.cls[0].item())
    class_name = result.names[class_id]
    
    return {
        "class_name": class_name,
        "confidence": round(confidence, CONFIDENCE_DECIMALS),
        "box": [round(c, COORDINATE_DECIMALS) for c in coords]
    }