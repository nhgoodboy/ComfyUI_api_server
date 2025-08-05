# 日志系统使用指南

## 概述

ComfyUI工作流服务器使用统一的结构化日志系统，提供：
- 结构化JSON格式日志
- 上下文追踪（request_id, user_id, workflow_id）
- 分类化日志记录
- 自动日志轮转
- 性能监控支持

## 快速开始

### 1. 导入日志系统

```python
from app.utils.logging import get_logger, LogCategory, LoggingContextManager

# 获取日志记录器
logger = get_logger(__name__)
```

### 2. 基础日志记录

```python
# 基础日志
logger.info("服务启动成功")
logger.error("连接失败", error=exception_obj)

# 分类日志
logger.info("用户登录", category=LogCategory.SECURITY)
logger.debug("SQL查询执行", category=LogCategory.DATABASE)
```

### 3. 结构化日志

```python
# 带额外数据的日志
logger.info(
    "工作流执行完成",
    category=LogCategory.WORKFLOW,
    extra_data={
        "workflow_id": "clay_style_transform",
        "duration": 15.2,
        "output_count": 3,
        "user_id": "user_123"
    }
)
```

### 4. 上下文管理

```python
# 设置请求上下文
with LoggingContextManager(request_id="req_123", user_id="user_456"):
    logger.info("处理用户请求")  # 自动包含request_id和user_id
    
    # 嵌套上下文
    with LoggingContextManager(workflow_id="workflow_789"):
        logger.info("执行工作流")  # 包含所有上下文信息
```

## 日志分类

### LogCategory 枚举

- `SYSTEM`: 系统级别日志（启动、关闭、配置）
- `REQUEST`: HTTP请求日志
- `WORKFLOW`: 工作流执行日志
- `RPC`: RPC调用日志
- `WEBSOCKET`: WebSocket通信日志
- `FILE`: 文件操作日志
- `DATABASE`: 数据库操作日志
- `SECURITY`: 安全相关日志
- `PERFORMANCE`: 性能监控日志
- `BUSINESS`: 业务逻辑日志

## 便捷方法

### 请求日志

```python
# 请求开始
logger.request_start(
    method="POST",
    url="/api/workflow/execute",
    user_agent="Mozilla/5.0...",
    client_ip="192.168.1.100"
)

# 请求结束
logger.request_end(
    method="POST", 
    url="/api/workflow/execute",
    status_code=200,
    duration=2.5
)
```

### 工作流日志

```python
# 工作流事件
logger.workflow_event(
    event="started",
    workflow_id="clay_style_transform",
    user_id="user_123",
    params={"style": "clay", "strength": 0.8}
)

logger.workflow_event(
    event="completed",
    workflow_id="clay_style_transform", 
    duration=15.2,
    output_files=["output_1.jpg", "output_2.jpg"]
)
```

### RPC调用日志

```python
# 成功的RPC调用
logger.rpc_call(
    method="workflow.execute",
    duration=1.2,
    request_id="req_123"
)

# 失败的RPC调用
logger.rpc_call(
    method="workflow.execute",
    error=exception_obj,
    request_id="req_123"
)
```

### 性能监控

```python
# 记录性能指标
logger.performance_metric(
    metric_name="workflow_execution_time",
    value=15.2,
    unit="seconds",
    workflow_id="clay_style_transform"
)

logger.performance_metric(
    metric_name="memory_usage",
    value=512.5,
    unit="MB"
)
```

## 配置选项

### 环境变量

```bash
# 日志级别：DEBUG, INFO, WARNING, ERROR, CRITICAL
LOG_LEVEL=INFO

# 日志格式：json, text  
LOG_FORMAT=json

# 其他日志相关配置
ENABLE_DETAILED_STATS=true
```

### 配置示例

```python
from app.config import get_settings

settings = get_settings()
logging_config = settings.get_logging_config()

# 自动配置：
# - 控制台输出（彩色，结构化）
# - 文件输出（带轮转，最大20MB，保留10个文件）
# - 第三方库日志级别控制
```

## 日志输出格式

### JSON格式示例

```json
{
  "timestamp": "2024-01-15T10:30:45.123Z",
  "level": "INFO", 
  "logger": "app.services.workflow_task_service",
  "category": "workflow",
  "message": "工作流执行完成",
  "context": {
    "request_id": "req_12345",
    "user_id": "user_456", 
    "workflow_id": "clay_style_transform"
  },
  "data": {
    "duration": 15.2,
    "output_count": 3,
    "success": true
  }
}
```

### 错误日志示例

```json
{
  "timestamp": "2024-01-15T10:35:22.456Z",
  "level": "ERROR",
  "logger": "app.services.comfyui_service", 
  "category": "system",
  "message": "ComfyUI连接失败",
  "context": {
    "request_id": "req_12346"
  },
  "error": {
    "type": "ConnectionError",
    "message": "Connection refused", 
    "traceback": "Traceback (most recent call last):\n..."
  }
}
```

## 最佳实践

### 1. 日志级别使用

- `DEBUG`: 详细的调试信息，仅开发环境
- `INFO`: 一般信息，业务流程关键节点
- `WARNING`: 警告信息，可能的问题
- `ERROR`: 错误信息，需要关注的问题
- `CRITICAL`: 严重错误，系统无法继续运行

### 2. 消息格式

```python
# 好的示例
logger.info("用户认证成功", extra_data={"user_id": "123", "method": "jwt"})
logger.error("数据库连接失败", error=e, extra_data={"database": "main", "retry_count": 3})

# 避免的示例  
logger.info(f"用户{user_id}认证成功使用{method}")  # 难以解析
logger.error("出错了")  # 信息不足
```

### 3. 上下文使用

```python
# 在请求处理开始时设置上下文
async def handle_request(request):
    request_id = str(uuid4())
    with LoggingContextManager(request_id=request_id):
        # 所有日志自动包含request_id
        logger.info("开始处理请求")
        result = await process_request(request)
        logger.info("请求处理完成")
        return result
```

### 4. 敏感信息处理

```python
# 避免记录敏感信息
logger.info("用户登录", extra_data={
    "user_id": user.id,  # OK
    "username": user.username,  # OK  
    # "password": password,  # 绝对不要记录
    # "token": auth_token,  # 不要记录完整token
})

# 可以记录token的部分信息用于调试
logger.debug("Token验证", extra_data={
    "token_prefix": token[:10] + "...",
    "token_valid": is_valid
})
```

### 5. 性能考虑

```python
# 避免在循环中过度记录
for item in large_list:
    # logger.debug(f"处理项目: {item}")  # 避免
    process_item(item)

# 使用批量日志或采样
if len(large_list) > 0:
    logger.info(f"开始批量处理", extra_data={"count": len(large_list)})
    
# 或者按间隔记录
for i, item in enumerate(large_list):
    if i % 100 == 0:
        logger.debug(f"处理进度", extra_data={"current": i, "total": len(large_list)})
```

## 日志查询和分析

### 1. 基础查询

```bash
# 查看所有错误日志
grep '"level":"ERROR"' logs/app.log

# 查看特定请求的所有日志
grep '"request_id":"req_12345"' logs/app.log

# 查看工作流相关日志
grep '"category":"workflow"' logs/app.log
```

### 2. 使用 jq 进行复杂查询

```bash
# 统计各级别日志数量
cat logs/app.log | jq -r '.level' | sort | uniq -c

# 查看特定时间范围的错误
cat logs/app.log | jq 'select(.timestamp > "2024-01-15T10:00:00Z" and .level == "ERROR")'

# 分析工作流执行时间
cat logs/app.log | jq 'select(.category == "workflow" and .data.duration) | {workflow_id, duration: .data.duration}'
```

### 3. 监控和告警

推荐使用 ELK Stack (Elasticsearch, Logstash, Kibana) 或类似工具：

- 实时日志收集和索引
- 可视化仪表板
- 错误率监控和告警
- 性能指标追踪

## 故障排查

### 1. 常见问题

**问题**: 日志文件过大
**解决**: 检查日志轮转设置，降低日志级别

**问题**: 日志格式混乱
**解决**: 确保使用统一的结构化日志记录器

**问题**: 缺少上下文信息
**解决**: 在请求处理入口使用 LoggingContextManager

### 2. 调试技巧

```python
# 临时启用调试日志
import logging
logging.getLogger("app.services.workflow").setLevel(logging.DEBUG)

# 添加调试断点日志
logger.debug("调试断点", extra_data={"variables": locals()})
```