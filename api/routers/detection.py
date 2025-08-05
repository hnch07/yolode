"""
目标检测路由
"""
from fastapi import APIRouter, UploadFile, File
from fastapi.responses import JSONResponse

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