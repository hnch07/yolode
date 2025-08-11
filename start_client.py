#!/usr/bin/env python3
"""
YOLO实时检测客户端启动器
"""
import sys
import subprocess
import importlib.util

def check_dependencies():
    """检查依赖包"""
    required_packages = [
        ('tkinter', 'tkinter'),
        ('cv2', 'opencv-python'), 
        ('PIL', 'Pillow'),
        ('websockets', 'websockets')
    ]
    
    missing_packages = []
    
    for package_name, pip_name in required_packages:
        try:
            if package_name == 'tkinter':
                import tkinter
            elif package_name == 'cv2':
                import cv2
                print(f"✅ OpenCV版本: {cv2.__version__}")
            elif package_name == 'PIL':
                from PIL import Image, ImageTk
                print(f"✅ Pillow版本: {Image.__version__}")
            elif package_name == 'websockets':
                import websockets
                print(f"✅ WebSockets版本: {websockets.__version__}")
        except ImportError:
            missing_packages.append((package_name, pip_name))
    
    if missing_packages:
        print("❌ 缺少以下依赖包:")
        for pkg_name, pip_name in missing_packages:
            print(f"   - {pkg_name} (安装命令: pip install {pip_name})")
        print("\n请先安装缺少的包，然后重新运行客户端")
        return False
    
    return True

def check_camera():
    """检查摄像头可用性"""
    try:
        import cv2
        cap = cv2.VideoCapture(0)
        if cap.isOpened():
            ret, frame = cap.read()
            cap.release()
            if ret:
                print("✅ 摄像头检查通过")
                return True
            else:
                print("⚠️  摄像头可以打开但无法读取画面")
                return True  # 仍然允许启动
        else:
            print("⚠️  无法打开摄像头，可能需要在应用中手动选择摄像头")
            return True  # 仍然允许启动
    except Exception as e:
        print(f"⚠️  摄像头检查出错: {e}")
        return True  # 仍然允许启动

def main():
    """主启动函数"""
    print("🚀 启动YOLO实时检测客户端...")
    print("=" * 60)
    
    # 检查依赖
    print("📦 检查依赖包...")
    if not check_dependencies():
        input("\n按Enter键退出...")
        return
    
    print("\n📹 检查摄像头...")
    check_camera()
    
    print("\n📱 启动GUI应用程序...")
    print("=" * 60)
    print("使用说明:")
    print("1. 点击'启动摄像头'按钮启动摄像头")
    print("2. 确保YOLO服务器已启动 (python main.py)")
    print("3. 点击'连接服务器'连接到检测服务")
    print("4. 点击'开始检测'开始实时检测")
    print("=" * 60)
    
    try:
        # 导入并启动客户端应用
        from client_app import main as run_client
        run_client()
        
    except KeyboardInterrupt:
        print("\n用户中断程序")
    except Exception as e:
        print(f"❌ 启动失败: {e}")
        print("\n可能的解决方案:")
        print("1. 确保所有依赖包已正确安装")
        print("2. 检查摄像头是否被其他程序占用")
        print("3. 确保有GUI显示环境")
        input("\n按Enter键退出...")

if __name__ == "__main__":
    main()