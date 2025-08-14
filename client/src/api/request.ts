// src/utils/request.ts

import axios, { AxiosResponse } from 'axios';
// 引入我们刚刚定义的通用响应结构

// 1. 创建 Axios 实例
const service = axios.create({
  baseURL: '/api/v1',
});

// 2. 请求拦截器 



// 3. 【重点改造】响应拦截器
service.interceptors.response.use(
  // 注意这里的泛型，我们期望收到的响应体是 ApiResponse<any> 结构
  (response: AxiosResponse<ApiResponse>) => {
    const res = response.data;

    // 业务码不为 200，表示业务逻辑错误
    if (res.code !== 200) {
      // showMessage(res.message || 'Error');
      console.error(res.message || 'Error');
      return Promise.reject(new Error(res.message || 'Error'));
    } else {
      // 业务码为 200，请求成功
      // 【核心改动】我们直接返回 data 字段，让业务代码更纯粹
      return res.data;
    }
  },
  (error) => {
    // 处理 HTTP 状态码错误
    console.error('Response Error:', error.message);
    // showMessage(error.message);
    return Promise.reject(error);
  }
);

export default service;