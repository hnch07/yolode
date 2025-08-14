// src/stores/detection.ts

import { detectImageApi, type DetectData } from "@/api";
import { defineStore } from "pinia";
interface DetectionState {
  sourceImageUrl: string | null;
  detectionResults: DetectData | null; // 存储检测结果
  status: "idle" | "loading" | "success" | "error"; // 'idle', 'loading',
  confidenceThreshold: number; // 默认只显示置信度高于0.7的结果
}
export const useDetectionStore = defineStore("detection", {
  /**
   * State: 定义所有状态的初始值
   */
  state: (): DetectionState => ({
    sourceImageUrl: null,
    detectionResults: null, // 存储检测结果
    status: "idle",
    confidenceThreshold: 0.7, // 默认只显示置信度高于0.7的结果
  }),
  getters: {},
  actions: {
    setSourceImageUrl(url: string | null) {
      this.sourceImageUrl = url;
    },
   
    // 处理图片上传和检测
    async detectImage(formData: FormData) {
      try {
        this.status = "loading"; // 设置状态为加载中
        const response = await detectImageApi(formData);
        this.detectionResults = response || null;
        this.status = "success"; // 设置状态为成功
      } catch (error) {
        console.error("检测失败:", error);
      }
    },
    //  完全重置整个store到初始状态
    reset() {
      this.$reset();
    },
  },
});
