// src/api/image.ts

import request from "./request";
// 引入我们定义的类型

/** 单个检测目标的信息 */
interface DetectionItem {
  class_name: string;
  confidence: number;
  box: [number, number, number, number]; // [x_min, y_min, x_max, y_max]
}

/** 上传图片的信息 */
interface ImageInfo {
  filename: string;
  content_type: string;
  size: {
    width: number;
    height: number;
  };
}

/** detect 接口返回的 data 字段的结构 */
export interface DetectData {
  detections: DetectionItem[];
  total_count: number;
  image_info: ImageInfo;
}
/**
 * 上传图片进行检测
 * @param data 包含图片的 FormData 对象
 * @returns Promise<DetectData> - 返回一个 Promise，成功时会解析为包含检测结果的对象
 */
export const detectImageApi = (data: FormData): Promise<DetectData> => {
  return request.post<DetectData>("/detect", data) ;
};
