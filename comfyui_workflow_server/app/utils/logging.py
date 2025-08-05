"""
统一日志系统

提供结构化、标准化的日志功能，支持：
- 统一的日志格式和级别
- 结构化日志记录
- 上下文信息跟踪
- 性能监控
- 错误跟踪
"""

import json
import logging
import logging.handlers
import sys
import time
import traceback
from contextvars import ContextVar
from datetime import datetime
from enum import Enum
from pathlib import Path
from typing import Any, Dict, Optional, Union
from uuid import uuid4

# 全局上下文变量
REQUEST_ID_CONTEXT: ContextVar[Optional[str]] = ContextVar('request_id', default=None)
USER_ID_CONTEXT: ContextVar[Optional[str]] = ContextVar('user_id', default=None)
WORKFLOW_ID_CONTEXT: ContextVar[Optional[str]] = ContextVar('workflow_id', default=None)


class LogLevel(Enum):
    """标准化日志级别"""
    DEBUG = "DEBUG"
    INFO = "INFO"
    WARNING = "WARNING"
    ERROR = "ERROR"
    CRITICAL = "CRITICAL"


class LogCategory(Enum):
    """日志分类"""
    SYSTEM = "system"           # 系统级别日志
    REQUEST = "request"         # HTTP请求日志
    WORKFLOW = "workflow"       # 工作流执行日志
    RPC = "rpc"                # RPC调用日志
    WEBSOCKET = "websocket"     # WebSocket通信日志
    FILE = "file"              # 文件操作日志
    DATABASE = "database"       # 数据库操作日志
    SECURITY = "security"       # 安全相关日志
    PERFORMANCE = "performance" # 性能监控日志
    BUSINESS = "business"       # 业务逻辑日志


class StructuredLogger:
    """结构化日志记录器"""
    
    def __init__(self, name: str):
        self.logger_name = name
        self.base_logger = logging.getLogger(name)
    
    def _build_log_data(
        self,
        message: str,
        category: LogCategory,
        extra_data: Optional[Dict[str, Any]] = None,
        error: Optional[Exception] = None
    ) -> Dict[str, Any]:
        """构建结构化日志数据"""
        log_data = {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "level": None,  # 将在具体方法中设置
            "logger": self.logger_name,
            "category": category.value,
            "message": message,
            "context": {
                "request_id": REQUEST_ID_CONTEXT.get(),
                "user_id": USER_ID_CONTEXT.get(),
                "workflow_id": WORKFLOW_ID_CONTEXT.get(),
            }
        }
        
        # 添加额外数据
        if extra_data:
            log_data["data"] = extra_data
        
        # 添加错误信息
        if error:
            log_data["error"] = {
                "type": type(error).__name__,
                "message": str(error),
                "traceback": traceback.format_exc() if self.base_logger.isEnabledFor(logging.DEBUG) else None
            }
        
        # 清理空值
        log_data["context"] = {k: v for k, v in log_data["context"].items() if v is not None}
        
        return log_data
    
    def debug(
        self,
        message: str,
        category: LogCategory = LogCategory.SYSTEM,
        extra_data: Optional[Dict[str, Any]] = None,
        error: Optional[Exception] = None
    ) -> None:
        """记录DEBUG级别日志"""
        log_data = self._build_log_data(message, category, extra_data, error)
        log_data["level"] = LogLevel.DEBUG.value
        self.base_logger.debug(json.dumps(log_data, ensure_ascii=False))
    
    def info(
        self,
        message: str,
        category: LogCategory = LogCategory.SYSTEM,
        extra_data: Optional[Dict[str, Any]] = None
    ) -> None:
        """记录INFO级别日志"""
        log_data = self._build_log_data(message, category, extra_data)
        log_data["level"] = LogLevel.INFO.value
        self.base_logger.info(json.dumps(log_data, ensure_ascii=False))
    
    def warning(
        self,
        message: str,
        category: LogCategory = LogCategory.SYSTEM,
        extra_data: Optional[Dict[str, Any]] = None,
        error: Optional[Exception] = None
    ) -> None:
        """记录WARNING级别日志"""
        log_data = self._build_log_data(message, category, extra_data, error)
        log_data["level"] = LogLevel.WARNING.value
        self.base_logger.warning(json.dumps(log_data, ensure_ascii=False))
    
    def error(
        self,
        message: str,
        category: LogCategory = LogCategory.SYSTEM,
        extra_data: Optional[Dict[str, Any]] = None,
        error: Optional[Exception] = None
    ) -> None:
        """记录ERROR级别日志"""
        log_data = self._build_log_data(message, category, extra_data, error)
        log_data["level"] = LogLevel.ERROR.value
        self.base_logger.error(json.dumps(log_data, ensure_ascii=False))
    
    def critical(
        self,
        message: str,
        category: LogCategory = LogCategory.SYSTEM,
        extra_data: Optional[Dict[str, Any]] = None,
        error: Optional[Exception] = None
    ) -> None:
        """记录CRITICAL级别日志"""
        log_data = self._build_log_data(message, category, extra_data, error)
        log_data["level"] = LogLevel.CRITICAL.value
        self.base_logger.critical(json.dumps(log_data, ensure_ascii=False))
    
    # 便捷方法
    def request_start(self, method: str, url: str, **kwargs) -> None:
        """记录请求开始"""
        self.info(
            f"Request started: {method} {url}",
            category=LogCategory.REQUEST,
            extra_data={"method": method, "url": str(url), **kwargs}
        )
    
    def request_end(self, method: str, url: str, status_code: int, duration: float, **kwargs) -> None:
        """记录请求结束"""
        level_method = self.info if status_code < 400 else self.warning if status_code < 500 else self.error
        level_method(
            f"Request completed: {method} {url} - {status_code} ({duration:.3f}s)",
            category=LogCategory.REQUEST,
            extra_data={
                "method": method,
                "url": str(url),
                "status_code": status_code,
                "duration": duration,
                **kwargs
            }
        )
    
    def workflow_event(self, event: str, workflow_id: str, **kwargs) -> None:
        """记录工作流事件"""
        self.info(
            f"Workflow {event}: {workflow_id}",
            category=LogCategory.WORKFLOW,
            extra_data={"event": event, "workflow_id": workflow_id, **kwargs}
        )
    
    def rpc_call(self, method: str, duration: Optional[float] = None, error: Optional[Exception] = None, **kwargs) -> None:
        """记录RPC调用"""
        message = f"RPC call: {method}"
        if error:
            self.error(message, category=LogCategory.RPC, extra_data={"method": method, "duration": duration, **kwargs}, error=error)
        else:
            self.info(message, category=LogCategory.RPC, extra_data={"method": method, "duration": duration, **kwargs})
    
    def performance_metric(self, metric_name: str, value: float, unit: str = "ms", **kwargs) -> None:
        """记录性能指标"""
        self.info(
            f"Performance metric: {metric_name} = {value}{unit}",
            category=LogCategory.PERFORMANCE,
            extra_data={"metric": metric_name, "value": value, "unit": unit, **kwargs}
        )


class LoggingContextManager:
    """日志上下文管理器"""
    
    def __init__(self, request_id: Optional[str] = None, user_id: Optional[str] = None, workflow_id: Optional[str] = None):
        self.request_id = request_id or str(uuid4())
        self.user_id = user_id
        self.workflow_id = workflow_id
        self._tokens = []
    
    def __enter__(self):
        self._tokens.append(REQUEST_ID_CONTEXT.set(self.request_id))
        if self.user_id:
            self._tokens.append(USER_ID_CONTEXT.set(self.user_id))
        if self.workflow_id:
            self._tokens.append(WORKFLOW_ID_CONTEXT.set(self.workflow_id))
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        for token in reversed(self._tokens):
            if hasattr(token, 'var'):  # 检查是否为有效的context token
                token.var.delete(token)


def get_logger(name: str) -> StructuredLogger:
    """获取结构化日志记录器"""
    return StructuredLogger(name)


def setup_logging_config(
    log_level: str = "INFO",
    log_format: str = "json",
    log_file: Optional[str] = None,
    log_dir: Optional[Path] = None,
    max_file_size: int = 10 * 1024 * 1024,  # 10MB
    backup_count: int = 5
) -> Dict[str, Any]:
    """设置完整的日志配置"""
    
    handlers = {}
    
    # 控制台处理器
    if log_format == "json":
        console_formatter = {
            "class": "logging.Formatter",
            "format": "%(message)s"  # 结构化日志器已经是JSON格式
        }
    else:
        console_formatter = {
            "class": "logging.Formatter", 
            "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        }
    
    handlers["console"] = {
        "class": "logging.StreamHandler",
        "formatter": "console",
        "level": log_level,
        "stream": "ext://sys.stdout"
    }
    
    # 文件处理器（带轮转）
    if log_file or log_dir:
        if log_dir:
            log_dir = Path(log_dir)
            log_dir.mkdir(exist_ok=True, parents=True)
            log_file = log_dir / "app.log"
        
        handlers["file"] = {
            "class": "logging.handlers.RotatingFileHandler", 
            "formatter": "file",
            "level": log_level,
            "filename": str(log_file),
            "maxBytes": max_file_size,
            "backupCount": backup_count,
            "encoding": "utf-8"
        }
    
    config = {
        "version": 1,
        "disable_existing_loggers": False,
        "formatters": {
            "console": console_formatter,
            "file": {
                "class": "logging.Formatter",
                "format": "%(message)s"
            }
        },
        "handlers": handlers,
        "root": {
            "level": log_level,
            "handlers": list(handlers.keys())
        },
        "loggers": {
            # 应用日志器
            "app": {
                "level": log_level,
                "handlers": list(handlers.keys()),
                "propagate": False
            },
            "comfyui_client": {
                "level": log_level,
                "handlers": list(handlers.keys()),
                "propagate": False
            },
            # 第三方库日志器
            "uvicorn": {
                "level": "INFO",
                "handlers": ["console"],
                "propagate": False
            },
            "uvicorn.access": {
                "level": "WARNING",  # 减少访问日志噪音
                "handlers": ["console"],
                "propagate": False
            },
            "fastapi": {
                "level": "INFO",
                "handlers": ["console"], 
                "propagate": False
            },
            "aiohttp": {
                "level": "WARNING",
                "handlers": ["console"],
                "propagate": False
            }
        }
    }
    
    return config