/**
 * 通用的后端 API 响应结构
 * T 代表 data 字段的类型
 */
interface ApiResponse<T = any> {
  code: number;
  message: string;
  data: T;
}
