# Dreamera - AI图像工作流平台

<div align="center">

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green.svg)
![ComfyUI](https://img.shields.io/badge/ComfyUI-Compatible-orange.svg)

**基于ComfyUI的智能图像处理工作流平台**

提供标准化API接口，支持多种AI图像处理工作流

</div>

## ✨ 主要功能

- 🎨 **多种风格转换**: 黏土风格、动漫风格、人脸替换等
- 🚀 **高性能处理**: 基于RPC协议的异步处理架构
- 📡 **实时状态**: WebSocket实时任务状态推送
- 🔧 **易于集成**: 标准化JSON-RPC 2.0 API接口
- 📁 **智能文件管理**: 自动文件处理和存储管理

## 🖼️ 支持的工作流

### 1. 黏土风格转换 (clay_style_transform)
将普通图片转换为可爱的3D黏土风格效果

### 2. 动漫风格转换 (anime_style_transform)  
将照片转换为动漫/漫画风格图像

### 3. 人物场景融合 (person_scene_merge)
智能将人物与背景场景进行自然融合

### 4. 人脸替换 (face_swap)
使用InstantID技术进行高质量人脸替换

## 🏗️ 项目架构

```
Dreamera/
├── comfyui_workflow_server/    # 核心工作流服务器
│   ├── app/                    # 主应用代码
│   ├── comfyui_client/         # ComfyUI客户端库
│   ├── workflows/              # 工作流配置和模板
│   └── docs/                   # API文档
└── workflow_test_system/       # 测试和管理系统
    ├── app/                    # Web测试界面
    └── static/                 # 前端资源
```

## 🚀 快速开始

### 1. 环境要求
- Python 3.11+
- ComfyUI服务器运行中
- 至少4GB内存

### 2. 安装服务器
```bash
cd comfyui_workflow_server
pip install -r requirements.txt
cp env.template .env
# 编辑.env配置ComfyUI地址
python start.py
```

### 3. 启动测试系统（可选）
```bash
cd workflow_test_system
pip install -r requirements.txt
python run.py
```

### 4. 测试API
```bash
curl -X POST http://localhost:8000/rpc \
  -H "Content-Type: application/json" \
  -d '{
    "method": "workflow.list",
    "params": {},
    "id": "test_001"
  }'
```

## 📚 API使用示例

### 执行黏土风格转换
```bash
curl -X POST http://localhost:8000/rpc \
  -H "Content-Type: application/json" \
  -d '{
    "method": "workflow.execute",
    "params": {
      "request_id": "clay_demo_001",
      "workflow_id": "clay_style_transform",
      "params": {
        "input_image": "https://example.com/image.jpg"
      }
    },
    "id": "execute_clay"
  }'
```

### 人脸替换处理
```bash
curl -X POST http://localhost:8000/rpc \
  -H "Content-Type: application/json" \
  -d '{
    "method": "workflow.execute",
    "params": {
      "request_id": "face_swap_001",
      "workflow_id": "face_swap",
      "params": {
        "reference_image": "https://example.com/reference.jpg",
        "target_image": "https://example.com/target.jpg"
      }
    },
    "id": "execute_face_swap"
  }'
```

## 🔧 配置说明

主要环境变量：
```env
# ComfyUI服务器
COMFYUI_HOST=localhost
COMFYUI_PORT=8188

# 服务器设置  
PORT=8000
DEBUG=false

# 文件限制
MAX_FILE_SIZE=52428800  # 50MB
```

## 📊 系统监控

访问以下端点获取系统信息：
- `GET /health` - 健康检查
- `POST /rpc` + `system.get_stats` - 系统统计
- `POST /rpc` + `workflow.list` - 可用工作流

## 🐳 Docker部署

```bash
# 构建镜像
cd comfyui_workflow_server
docker build -t dreamera-server .

# 运行服务
docker run -d \
  --name dreamera \
  -p 8000:8000 \
  -v $(pwd)/outputs:/app/outputs \
  -e COMFYUI_HOST=host.docker.internal \
  dreamera-server
```

## 📖 文档

- 📘 [完整API文档](./comfyui_workflow_server/docs/API_接入文档.md)
- 📗 [服务器详细文档](./comfyui_workflow_server/README.md)
- 🔧 [工作流配置指南](./comfyui_workflow_server/workflows/workflows.yaml)

## 🤝 参与贡献

1. Fork项目
2. 创建功能分支 (`git checkout -b feature/AmazingFeature`)
3. 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启Pull Request

## 📝 许可证

本项目采用MIT许可证 - 查看 [LICENSE](LICENSE) 了解详情。

## 📞 技术支持

- 💬 提交Issue反馈问题
- 📚 查看详细文档
- 🚀 参与开源贡献

---

<div align="center">
Made with ❤️ for AI Image Processing
</div>