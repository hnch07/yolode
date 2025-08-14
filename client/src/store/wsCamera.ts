import webSocketManager from '@/api/ws';
import { defineStore } from 'pinia';

interface DetectionState {
  connectionId: string;
  status: 'connected' | 'disconnected' | 'connecting' | 'error';
  streamImgUrl: any | null;
  error: string | null;
}

export const useWsCameraStore = defineStore('ws-camera', {
  state: (): DetectionState => ({
    connectionId: 'camera-stream',
    status: 'disconnected',
    streamImgUrl: null,
    error: null,
  }),

  getters: {
    isConnected(state): boolean {
      return state.status === 'connected';
    },
    statusDisplay(state): { text: string; class: string } {
      switch (state.status) {
        case 'connected':
          return { text: '已连接', class: 'connected' };
        case 'connecting':
          return { text: '正在连接...', class: 'connecting' };
        case 'error':
          return { text: '连接错误', class: 'disconnected' };
        case 'disconnected':
        default:
          return { text: '连接监控', class: 'disconnected' };
      }
    },
  },

  // 3. Actions: 定义可以修改 state 的方法，处理业务逻辑和异步操作
  actions: {
    connect() {
      if (this.status === 'connected' || this.status === 'connecting') {
        console.warn("已经在连接或已连接，无需重复操作。");
        return;
      }

      this.status = 'connecting';

      webSocketManager.connect(
        this.connectionId,
        'stream',
        {
          onOpen: () => {
            this.status = 'connected';
            this.error = null;
            console.log("Store: WebSocket 连接已建立。");
          },
          onMessage: (data) => {
            if (data.type === 'image_frame') {
              this.streamImgUrl = data.url;
            }
          },
          onError: () => {
            this.status = 'error';
            this.error = 'WebSocket 连接发生错误。';
            console.error("Store: WebSocket 发生错误。");
          },
          onClose: (event) => {
            this.status = 'disconnected';
            console.log("Store: WebSocket 连接已关闭。", event.reason);
          },
        }
      );
    },

    disconnect() {
      this.streamImgUrl = null;
      webSocketManager.disconnect(this.connectionId);
    },

    sendMessage(message: object) {
      if (!this.isConnected) {
        console.error("无法发送消息，因为 WebSocket 未连接。");
        return;
      }
      webSocketManager.sendMessage(this.connectionId, message);
    },
  },
});