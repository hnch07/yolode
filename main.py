"""
项目启动脚本
"""
import uvicorn
from app import app

def main():
    """主启动函数"""
    print("🚀 启动 YOLOv11n 目标检测 API 服务...")
    print("📖 API 文档地址: http://localhost:8000/docs")
    print("🔍 ReDoc 文档: http://localhost:8000/redoc")
    print("❤️  健康检查: http://localhost:8000/health")
    print("🎯 检测接口: http://localhost:8000/api/v1/detect")
    print("-" * 50)
    
    uvicorn.run(
        "app:app",
        host="0.0.0.0", 
        port=8000,
        reload=True,  # 开发环境启用自动重载
        access_log=True,
        log_level="info"
    )

if __name__ == "__main__":
    main()