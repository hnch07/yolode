import request from "./request";

export const getCameraStreamApi = () => {
  return request.get("/video_feed");
};

interface WebSocketCallbacks {
  onOpen: (event: Event) => void;
  onMessage: (data: any) => void;
  onError: (event: Event) => void;
  onClose: (event: CloseEvent) => void;
}

interface WebSocketConnection {
  websocket: WebSocket;
  callbacks: WebSocketCallbacks;
  type: string;
}

class WebSocketManager {
  private connections: Map<string, WebSocketConnection> = new Map();
  private readonly baseUrls = {
    stream: `ws://10.0.0.37:8085/api/v1/ws/video`,
    detect: `ws://10.0.0.37:8085/api/v1/ws/realtime-detect`
  };

  connect(connectionId: string, type: 'stream' | 'detect', callbacks: WebSocketCallbacks) {
    if (this.connections.has(connectionId)) {
      const connection = this.connections.get(connectionId)!;
      if (connection.websocket.readyState === WebSocket.OPEN) {
        console.warn(`WebSocket连接 ${connectionId} 已存在且已连接，请勿重复连接。`);
        return;
      }
    }

    const wsUrl = this.baseUrls[type];
    console.log(`正在连接到 WebSocket [${connectionId}]: ${wsUrl}`);
    
    const websocket = new WebSocket(wsUrl);
    const connection: WebSocketConnection = {
      websocket,
      callbacks,
      type
    };

    websocket.onopen = (event) => {
      console.log(`WebSocket连接 [${connectionId}] 已成功建立。`);
      callbacks.onOpen(event);
    };

    websocket.onmessage = (event) => {
      try {
        if (event.data instanceof Blob) {
          const imageBlob = event.data;
          const imageUrl = URL.createObjectURL(imageBlob);
          callbacks.onMessage({
            type: 'image_frame',
            url: imageUrl,
            blob: imageBlob,
            connectionId
          });
        } else if (typeof event.data === 'string') {
          try {
            const jsonData = JSON.parse(event.data);
            callbacks.onMessage({
              type: 'json_message',
              data: jsonData,
              connectionId
            });
          } catch (error) {
            console.error(`解析 WebSocket JSON 消息失败 [${connectionId}]:`, error, "收到的原始数据:", event.data);
          }
        } else {
          console.warn(`收到了未知类型的 WebSocket 消息 [${connectionId}]:`, event.data);
        }
      } catch (error) {
        console.error(`解析 WebSocket 消息失败 [${connectionId}]:`, error);
      }
    };

    websocket.onerror = (event) => {
      console.error(`WebSocket 发生错误 [${connectionId}]:`, event);
      callbacks.onError(event);
    };

    websocket.onclose = (event) => {
      console.log(`WebSocket连接已关闭 [${connectionId}]:`, event.reason);
      callbacks.onClose(event);
      this.connections.delete(connectionId);
    };

    this.connections.set(connectionId, connection);
  }

  sendMessage(connectionId: string, message: object) {
    const connection = this.connections.get(connectionId);
    if (connection && connection.websocket.readyState === WebSocket.OPEN) {
      connection.websocket.send(JSON.stringify(message));
    } else {
      console.error(`无法发送消息，WebSocket连接 [${connectionId}] 未打开。`);
    }
  }

  disconnect(connectionId: string) {
    const connection = this.connections.get(connectionId);
    if (connection) {
      connection.websocket.close(1000, "用户主动断开连接");
      this.connections.delete(connectionId);
    }
  }

  disconnectAll() {
    for (const [connectionId] of this.connections) {
      this.disconnect(connectionId);
    }
  }

  getConnection(connectionId: string): WebSocketConnection | undefined {
    return this.connections.get(connectionId);
  }

  getAllConnections(): Map<string, WebSocketConnection> {
    return new Map(this.connections);
  }

  isConnected(connectionId: string): boolean {
    const connection = this.connections.get(connectionId);
    return connection?.websocket.readyState === WebSocket.OPEN ?? false;
  }
}

const webSocketManager = new WebSocketManager();
export default webSocketManager;