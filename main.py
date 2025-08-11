"""
项目启动脚本
"""
import uvicorn
from app import app

def main():
    """主启动函数"""
    print("🚀 启动 YOLOv11n 目标检测 API 服务...")
    print("❤️  健康检查: http://localhost:8085/health")
    print("-" * 50)
    
    uvicorn.run(
        "app:app",
        host="0.0.0.0", 
        port=8085,
        reload=True,  # 开发环境启用自动重载
        access_log=True,
        log_level="info"
    )

if __name__ == "__main__":
    main()