"""
健康检查路由
"""
from fastapi import APIRouter
from fastapi.responses import JSONResponse

from core.models import StandardResponse, success_response, error_response
from core.config import StatusCode, Messages
from api.services.detection import detection_service

router = APIRouter(prefix="", tags=["健康检查"])


@router.get("/", response_model=StandardResponse)
def read_root():
    """根路由 - API 首页"""
    return success_response(
        message=Messages.WELCOME,
        data={
            "status": "ok", 
            "model_loaded": detection_service.is_model_loaded()
        }
    )


@router.get("/health", response_model=StandardResponse)
def health_check():
    """健康检查接口"""
    try:
        model_info = detection_service.get_model_info()
        health_data = {
            "status": "healthy",
            **model_info
        }
        return success_response(Messages.HEALTH_OK, health_data)
    except Exception as e:
        return JSONResponse(
            status_code=StatusCode.INTERNAL_ERROR,
            content=error_response(
                StatusCode.INTERNAL_ERROR, 
                f"{Messages.HEALTH_CHECK_ERROR}: {str(e)}"
            )
        )