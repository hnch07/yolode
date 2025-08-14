import cv2

def check_rtsp_simple(url):
    """
    一个简单的RTSP流检测函数。
    它会尝试打开流并读取第一帧。
    """
    print(f"正在尝试连接到: {url}")
    # 创建一个VideoCapture对象
    cap = cv2.VideoCapture(url)

    # 检查是否成功打开
    if not cap.isOpened():
        print("错误：无法打开视频流。请检查URL、网络连接或摄像头设置。")
        return False

    # 尝试读取一帧
    ret, frame = cap.read()

    if not ret:
        print("错误：可以连接到流，但无法读取视频帧。流可能已损坏或无数据。")
        cap.release() # 别忘了释放资源
        return False

    print("成功！视频流正常，并且已成功读取到一帧。")
    
    # 释放资源
    cap.release()
    return True

if __name__ == '__main__':
    # 修正后的URL，密码中的'@'被替换为'%40'
    camera_url = 'rtsp://admin:Bb331929@10.0.0.62:554/Streaming/Channels/101'
    
    # 调用函数进行检测
    is_stream_ok = check_rtsp_simple(camera_url)

    if is_stream_ok:
        print("\n结论：视频流地址有效且可用。")
    else:
        print("\n结论：视频流地址无效或当前不可用。")