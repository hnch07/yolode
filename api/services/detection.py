"""
YOLO 检测服务
"""
from typing import Optional, Dict, Any
from ultralytics import YOLO
from PIL import Image

from core.config import MODEL_PATH, Messages
from core.utils import format_detection_result


class YOLODetectionService:
    """YOLO 检测服务类"""
    
    def __init__(self):
        self.model: Optional[YOLO] = None
        self.load_model()
    
    def load_model(self) -> bool:
        """加载 YOLO 模型"""
        try:
            self.model = YOLO(str(MODEL_PATH))
            print(f"成功从 '{MODEL_PATH}' 加载 YOLOv11n 模型。")
            return True
        except Exception as e:
            print(f"加载模型失败: {e}")
            self.model = None
            return False
    
    def is_model_loaded(self) -> bool:
        """检查模型是否已加载"""
        return self.model is not None
    
    def detect_objects(self, image: Image.Image) -> Dict[str, Any]:
        """
        执行目标检测
        
        Args:
            image: PIL Image 对象
            
        Returns:
            检测结果字典
        """
        if not self.model:
            raise RuntimeError(Messages.MODEL_LOAD_ERROR)
        
        import time
        start_time = time.time()
        
        # 使用模型进行推理
        results = self.model(image)
        result = results[0]
        
        processing_time = (time.time() - start_time) * 1000  # 转换为毫秒
        
        # 处理检测结果
        detections = []
        if result.boxes is not None:
            for box in result.boxes:
                detection = format_detection_result(box, result)
                detections.append(detection)
        
        return {
            "detections": detections,
            "total_count": len(detections),
            "processing_time": round(processing_time, 1)
        }
    
    def get_model_info(self) -> Dict[str, Any]:
        """获取模型信息"""
        return {
            "model_loaded": self.is_model_loaded(),
            "model_path": str(MODEL_PATH) if self.is_model_loaded() else None
        }


# 全局检测服务实例
detection_service = YOLODetectionService()