# ComfyUI工作流服务器

<div align="center">

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-Latest-green.svg) 
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**基于RPC协议的高性能ComfyUI工作流微服务**

专为图像处理工作流设计的企业级API服务器

</div>

## ✨ 核心特性

### 🎨 强大的工作流配置系统
- **YAML配置驱动**: 通过简单的配置文件定义复杂工作流
- **参数化模板**: 支持动态参数映射和类型验证
- **即插即用**: 新增工作流无需修改代码，仅需配置文件
- **版本管理**: 工作流版本控制和向后兼容

### 🚀 现代化架构
- **JSON-RPC 2.0**: 标准化API协议，支持批量请求
- **实时WebSocket**: 任务状态实时推送和双向通信
- **异步处理**: 高并发处理能力，支持任务队列管理
- **微服务设计**: 轻量级、可扩展的服务架构

### 📁 完整的文件处理
- **智能上传**: 文件类型验证、大小限制、冲突处理
- **安全存储**: 分类存储、自动清理、外部访问控制
- **多格式支持**: JPG、PNG、WebP等主流图像格式

## 🎯 快速开始

### 环境要求
- Python 3.8+
- ComfyUI服务器运行中

### 安装部署
```bash
# 克隆项目
git clone <repository-url>
cd ComfyUI_api_server/comfyui_workflow_server

# 安装依赖
pip install -r requirements.txt

# 配置环境
cp .env.example .env
# 编辑.env文件设置ComfyUI地址

# 启动服务
python start.py
```

### 验证服务
```bash
# 健康检查
curl http://localhost:8000/health

# 获取可用工作流
curl -X POST http://localhost:8000/rpc \
  -H "Content-Type: application/json" \
  -d '{"method": "workflow.list", "params": {}, "id": "1"}'
```

## 🔧 工作流配置示例

以下是`workflows/workflows.yaml`的配置示例，展示了如何定义强大的参数化工作流：

```yaml
workflows:
  clay_style_transform:
    name: "黏土风格转换"
    description: "将输入图像转换为黏土风格的图像，呈现可爱、3D、立体效果"
    template_file: "clay_style_transform.json"
    estimated_time: 45
    tags: ["风格转换", "黏土风格", "3D效果", "可爱"]
    version: "1.0.0"
    
    parameters:
      input_image:
        type: "file"
        description: "输入图像文件"
        node_path: "1.inputs.image"  # 映射到ComfyUI节点路径
        required: true
        validation:
          accept: ["jpg", "jpeg", "png", "webp"]

  person_scene_merge:
    name: "人物场景融合"
    description: "将人物图片与场景图片融合，创造新的合成图像"
    template_file: "person_scene_merge.json"
    estimated_time: 60
    
    parameters:
      person_image:
        type: "file"
        description: "人物图片"
        node_path: "31.inputs.image"
        required: true
      
      scene_image:
        type: "file"  
        description: "场景图片"
        node_path: "30.inputs.image"
        required: true
      
      prompt:
        type: "string"
        description: "融合效果描述"
        default: "person in scenic environment, natural integration"
        node_path: "27.inputs.text"
        required: false
```

## 🎪 内置工作流

| 工作流 | 功能描述 | 预估时间 | 参数 |
|--------|----------|----------|------|
| **黏土风格转换** | 图像转黏土3D风格 | 45秒 | 输入图片 |
| **动漫风格转换** | 照片转动漫风格 | 45秒 | 输入图片 |
| **人物场景融合** | 智能人物场景合成 | 60秒 | 人物图片 + 场景图片 + 描述 |
| **人脸替换** | AI换脸技术 | 60秒 | 参考图片 + 目标图片 |

## 📡 API调用示例

### 执行工作流
```bash
curl -X POST http://localhost:8000/rpc \
  -H "Content-Type: application/json" \
  -d '{
    "method": "workflow.execute",
    "params": {
      "request_id": "my_task_001",
      "workflow_id": "clay_style_transform", 
      "params": {
        "input_image": "https://example.com/image.jpg"
      }
    },
    "id": "exec_001"
  }'
```

### 查询任务状态
```bash
curl -X POST http://localhost:8000/rpc \
  -H "Content-Type: application/json" \
  -d '{
    "method": "workflow.get_status",
    "params": {"request_id": "my_task_001"},
    "id": "status_001"
  }'
```

### WebSocket实时监控
```javascript
const ws = new WebSocket('ws://localhost:8000/ws/request/my_task_001');
ws.onmessage = (event) => {
    const status = JSON.parse(event.data);
    console.log('任务状态:', status);
};
```

## 🐳 Docker部署

```bash
# 构建镜像
docker build -t comfyui-workflow-server .

# 运行容器
docker run -d \
  --name comfyui-workflow \
  -p 8000:8000 \
  -v $(pwd)/outputs:/app/outputs \
  -v $(pwd)/workflows:/app/workflows \
  -e COMFYUI_HOST=host.docker.internal \
  comfyui-workflow-server
```

## 🔧 环境配置

关键配置项：
```env
# ComfyUI服务器地址
COMFYUI_HOST=localhost
COMFYUI_PORT=8188

# 服务器设置
HOST=0.0.0.0
PORT=8000
DEBUG=false

# 性能配置
MAX_CONCURRENT_WORKFLOWS=5
WORKFLOW_TASK_TIMEOUT=600
MAX_FILE_SIZE=52428800  # 50MB
```

## 📚 项目特色

- **配置驱动**: 工作流完全通过YAML配置，无需编程
- **类型安全**: 完整的参数验证和类型检查
- **实时反馈**: WebSocket推送任务进度和状态变化
- **生产就绪**: 包含监控、日志、错误处理等企业级功能
- **易于扩展**: 模块化设计，支持自定义工作流处理器

## 📖 完整文档

- [API接入文档](comfyui_workflow_server/docs/API_接入文档.md) - 完整的API使用指南
- [日志指南](comfyui_workflow_server/docs/logging_guide.md) - 日志配置和监控
- [测试系统](workflow_test_system/) - 前端测试界面

## 📄 许可证

MIT License - 查看 [LICENSE](LICENSE) 文件了解详情

---

<div align="center">

**Made with ❤️ for the ComfyUI Community**

</div>