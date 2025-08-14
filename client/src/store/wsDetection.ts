import webSocketManager from '@/api/ws';
import { defineStore } from 'pinia';

// Define an interface for a single detection
export interface Detection {
  box: [number, number, number, number];
  class_name: string;
  confidence: number;
}

interface DetectionState {
  connectionId: string;
  isConnected: boolean;
  isLoading: boolean;
  error: string | null;
  annotatedImage: string;
  detections: Detection[];
  totalCount: number;
  timestamp: string | null;
  processingTime: number | null;
}

export const useWsDetectionStore = defineStore('ws-detection', {
  state: (): DetectionState => ({
    connectionId: 'detection-stream',
    isConnected: false,
    isLoading: false,
    error: null,
    annotatedImage: '',
    detections: [],
    totalCount: 0,
    timestamp: null,
    processingTime: null,
  }),

  // Actions are methods that can be called to change the state
  actions: {
    async startDetection() {
      if (this.isConnected) return;

      this.isLoading = true;
      this.error = null;

      webSocketManager.connect(
        this.connectionId,
        'detect',
        {
          onOpen: () => {
            this.isConnected = true;
            this.isLoading = false;
            this.error = null;
            console.log("Store: Detection WebSocket 连接已建立。");
          },
          onMessage: (data) => {
            if (data.type === 'json_message') {
              const result = data.data;
              console.log("Store: 收到检测结果", result);
              
              if (result.type === 'detection_result') {
                this.annotatedImage = `data:image/jpeg;base64,${result.annotated_image}`;
                this.detections = result.detections || [];
                this.totalCount = result.total_count || 0;
                this.timestamp = result.timestamp;
                this.processingTime = result.processing_time;
              } else if (result.type === 'error') {
                this.error = result.message || 'Detection error';
                console.error("Store: 检测错误", result.message);
              }
            }
          },
          onError: () => {
            this.isConnected = false;
            this.isLoading = false;
            this.error = 'WebSocket 连接发生错误。';
            console.error("Store: Detection WebSocket 发生错误。");
          },
          onClose: (event) => {
            this.isConnected = false;
            this.isLoading = false;
            console.log("Store: Detection WebSocket 连接已关闭。", event.reason);
          },
        }
      );
    },

    stopDetection() {
      webSocketManager.disconnect(this.connectionId);
    },
  },
});