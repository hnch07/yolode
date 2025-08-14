// src/types/websocket.d.ts

// 定义WebSocket连接状态的字面量联合类型
type ConnectionStatus = 'connected' | 'disconnected' | 'error';

// 定义我们应用中消息载荷的接口
interface IMessagePayload {
    type: 'chat' | 'ping' | 'pong'; // 消息类型，用于区分不同消息
    user?: string;
    text?: string;
    timestamp?: number;
    // 可以根据你的业务需求添加更多字段
    [key: string]: any;
}

// 定义回调函数的类型
type MessageCallback = (message: IMessagePayload) => void;
type StatusCallback = (status: ConnectionStatus) => void;