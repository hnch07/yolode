# YOLOv11n 目标检测 API

基于 FastAPI 和 YOLOv11n 的目标检测 Web API 服务，提供高性能的实时目标检测功能。

## ✨ 项目特性

- 🚀 基于 FastAPI 的高性能异步 Web API
- 🤖 集成 YOLOv11n 和 YOLOv8n 目标检测模型
- 📱 统一的响应格式和完整的错误处理
- 🔍 支持多种图片格式 (JPG, PNG, BMP, TIFF, WEBP)
- 📚 自动生成的 API 文档
- 🛡️ 文件类型和大小验证

## 📁 项目结构
```
yolo/
├── api/                    # API 相关模块
│   ├── routers/           # 路由模块
│   │   ├── __init__.py
│   │   ├── health.py      # 健康检查路由
│   │   └── detection.py   # 目标检测路由
│   ├── services/          # 业务服务层
│   │   ├── __init__.py
│   │   └── detection.py   # 检测服务实现
│   └── __init__.py
├── core/                  # 核心模块
│   ├── __init__.py
│   ├── config.py          # 应用配置
│   ├── models.py          # 数据模型定义
│   └── utils.py           # 工具函数
├── models/                # AI 模型文件
│   ├── yolov11n.pt       # YOLOv11n 模型
│   └── yolov8n.pt        # YOLOv8n 模型
├── app.py                 # FastAPI 应用实例
├── main.py                # 应用启动入口
├── setup_model.py         # 模型下载脚本
└── requirements.txt       # Python 依赖包

```

## 🚀 快速开始

### 环境要求
- Python 3.8+
- 推荐使用虚拟环境

### 1. 克隆项目
```bash
git clone <repository-url>
cd yolo
```

### 2. 创建虚拟环境
```bash
conda conda create -n yolo_api python=3.10 -y

conda activate yolo_api
```

### 3. 安装依赖
```bash
pip install -r requirements.txt
```

### 4. 下载模型
```bash
python setup_model.py
```

### 5. 启动服务
```bash
python main.py
```

### 6. 访问服务
- API 文档: http://localhost:8000/docs
- ReDoc 文档: http://localhost:8000/redoc
- 健康检查: http://localhost:8000/health
- 检测接口: http://localhost:8000/api/v1/detect


### 主要接口

#### 1. 健康检查
- **GET** `/health`
- 检查服务状态和模型加载情况

#### 2. 目标检测
- **POST** `/api/v1/detect`
- 上传图片进行目标检测
- 支持格式: JPG, PNG, BMP, TIFF, WEBP
- 文件大小限制: 10MB


## 🔧 配置说明

核心配置在 `core/config.py` 中：
- `MAX_FILE_SIZE`: 文件大小限制 (默认 10MB)
- `ALLOWED_MIME_TYPES`: 支持的文件类型
- `MODEL_PATH`: 模型文件路径


## 🔗 相关链接

- [FastAPI 官方文档](https://fastapi.tiangolo.com/)
- [Ultralytics YOLOv11](https://github.com/ultralytics/ultralytics)
- [PyTorch 官方网站](https://pytorch.org/)
