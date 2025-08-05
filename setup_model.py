"""
模型下载和安装脚本
"""
from ultralytics import YOLO
import shutil
from pathlib import Path
from core.config import MODEL_DIR, MODEL_PATH

def download_and_setup_model():
    """下载并设置 YOLO 模型"""
    # 确保目标文件夹存在
    MODEL_DIR.mkdir(exist_ok=True)
    
    print(f"🔄 正在加载模型 'yolo11n.pt'... 如果本地不存在，将会自动下载。")
    
    try:
        # 这行代码会触发自动下载（如果需要）
        model = YOLO('yolo11n.pt')
        
        # 获取模型缓存路径
        downloaded_path = model.ckpt_path
        
        print(f"📦 模型已下载/缓存至: {downloaded_path}")
        
        # 将模型文件从缓存目录复制到我们的 models 文件夹
        if not MODEL_PATH.exists():
            shutil.copy(downloaded_path, MODEL_PATH)
            print(f"✅ 模型已成功复制到: {MODEL_PATH}")
        else:
            print(f"ℹ️  模型已存在于目标文件夹: {MODEL_PATH}")
            
        return True
        
    except Exception as e:
        print(f"❌ 模型下载失败: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("🤖 YOLO 模型下载器")
    print("=" * 50)
    
    success = download_and_setup_model()
    
    print("=" * 50)
    if success:
        print("🎉 模型设置完成！")
        print("💡 现在可以运行 'python main.py' 启动服务")
    else:
        print("💥 模型设置失败！")
    print("=" * 50)