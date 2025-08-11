# YOLO Detection Client

基于 Electron + Vue3 + Vite + TypeScript + Tailwind CSS 的目标检测客户端应用。

## 技术栈

- **Electron**: 桌面应用框架
- **Vue 3**: 前端框架，使用 Composition API
- **Vite**: 构建工具
- **TypeScript**: 类型安全
- **Tailwind CSS**: CSS 框架
- **pnpm**: 包管理器

## 项目结构

```
client/
├── electron/           # Electron 主进程文件
│   ├── main.ts        # 主进程入口
│   └── preload.ts     # 预加载脚本
├── src/               # Vue 应用源码
│   ├── components/    # 组件
│   ├── views/         # 页面
│   ├── App.vue        # 根组件
│   ├── main.ts        # Vue 应用入口
│   └── style.css      # 全局样式
├── public/            # 静态资源
├── package.json       # 项目配置
├── vite.config.ts     # Vite 配置
├── tailwind.config.js # Tailwind 配置
└── tsconfig.json      # TypeScript 配置
```

## 安装依赖

```bash
cd client
pnpm install
```

## 开发模式

```bash
# 启动开发服务器和 Electron 应用
pnpm electron:dev
```

## 构建应用

```bash
# 构建生产版本
pnpm electron:build

# 仅打包（不创建安装程序）
pnpm electron:pack
```

## 功能特性

- 🖼️ 图片上传（点击或拖拽）
- 🎯 实时目标检测
- 📊 检测结果展示
- 🔗 服务器连接状态监控
- 💻 现代化桌面应用界面

## API 接口

应用会连接到后端 API 服务：

- `GET /health` - 健康检查
- `POST /api/detect` - 目标检测

确保后端服务运行在 `http://localhost:8000`

## 开发说明

- 使用 Vue 3 Composition API + `<script setup>` 语法
- 采用 TypeScript 提供类型安全
- 使用 Tailwind CSS 进行样式设计
- Electron 进程间通信通过 preload 脚本实现