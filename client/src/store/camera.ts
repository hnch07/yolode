// src/stores/cameraStore.ts
import { defineStore } from "pinia";
import { shallowRef } from "vue"; // 引入 shallowRef

export const useCameraStore = defineStore("camera", {
  state: () => ({
    isCameraOn: false,
    availableCameras: [] as MediaDeviceInfo[],
    selectedCameraId: "" as string,
    stream: null as MediaStream | null,
    // 使用 shallowRef 来存储 DOM 元素，避免 Pinia 对其进行深度代理，提高性能
    videoElement: shallowRef<HTMLVideoElement | null>(null),
  }),
  actions: {
    /** 注册 video 元素到 store */
    setVideoElement(el: HTMLVideoElement | null) {
      this.videoElement = el;
    },

    /** 获取摄像头列表 */
    async getCameraList() {
      try {
        // 请求权限
        const tempStream = await navigator.mediaDevices.getUserMedia({
          video: true,
          audio: false,
        });
        // 拿到权限后立即关闭，我们只是为了获取设备列表
        tempStream.getTracks().forEach((track) => track.stop());

        const devices = await navigator.mediaDevices.enumerateDevices();
        this.availableCameras = devices.filter((d) => d.kind === "videoinput");

        if (this.availableCameras.length > 0 && !this.selectedCameraId) {
          this.selectedCameraId = this.availableCameras[0].deviceId;
        }
      } catch (err) {
        console.error("无法访问摄像头:", err);
        this.availableCameras = []; // 清空列表，UI上显示错误
      }
    },

    /** 开启摄像头 (不再需要参数) */
    async startCamera() {
      // 从 state 中获取 video 元素
      if (!this.videoElement) {
        console.error("Video element has not been set in the store.");
        return;
      }
      if (this.availableCameras.length === 0) {
        console.error("No cameras available.");
        return;
      }
      try {
        this.stream = await navigator.mediaDevices.getUserMedia({
          video: this.selectedCameraId
            ? { deviceId: { exact: this.selectedCameraId } }
            : true,
        });
        this.videoElement.srcObject = this.stream;
        // 等待 video 元素加载元数据后，再尝试播放，并捕获可能的异常
        this.videoElement.onloadedmetadata = () => {
          this.videoElement?.play().catch((error) => {
            console.warn("Autoplay was prevented or interrupted:", error);
            // 在这里可以处理自动播放失败的情况，比如显示一个播放按钮
          });
        };
        this.isCameraOn = true;
      } catch (err) {
        console.error("启动摄像头失败:", err);
      }
    },

    /** 关闭摄像头 (不再需要参数) */
    stopCamera() {
      if (this.stream) {
        this.stream.getTracks().forEach((track) => track.stop());
        this.stream = null;
      }
      // 从 state 中获取 video 元素
      if (this.videoElement) {
        this.videoElement.srcObject = null;
      }
      this.isCameraOn = false;
    },

    /** 切换摄像头 (不再需要参数) */
    async switchCamera() {
      if (this.isCameraOn) {
        this.stopCamera();
        // 稍作延迟以确保设备已释放
        await new Promise((resolve) => setTimeout(resolve, 100));
        await this.startCamera();
      }
    },

    /** 开关切换 (不再需要参数) */
    toggleCamera() {
      this.isCameraOn ? this.stopCamera() : this.startCamera();
    },
  },
});
