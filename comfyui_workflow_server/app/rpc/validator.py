"""
RPC参数验证器

负责验证RPC方法的输入参数
"""

import logging
import re
from typing import Any, Dict, Optional, Type, get_type_hints, List
from urllib.parse import urlparse
from pydantic import BaseModel, ValidationError
from .exceptions import RPCInvalidParams

logger = logging.getLogger(__name__)


class RPCValidator:
    """RPC参数验证器"""
    
    @staticmethod
    def validate_required_fields(params: Dict[str, Any], required_fields: List[str]) -> None:
        """验证必需字段"""
        missing_fields = []
        for field in required_fields:
            if field not in params:
                missing_fields.append(field)
        
        if missing_fields:
            raise RPCInvalidParams(
                message=f"缺少必需参数: {', '.join(missing_fields)}",
                field="required_fields",
                value=missing_fields
            )
    
    @staticmethod
    def validate_workflow_id(workflow_id: Any):
        """验证工作流ID"""
        if not workflow_id or not isinstance(workflow_id, str) or not workflow_id.strip():
            raise RPCInvalidParams(
                message="工作流ID不能为空",
                field="workflow_id", 
                value=workflow_id
            )
    
    @staticmethod
    def validate_request_id(request_id: Any):
        """验证请求ID"""
        if not request_id or not isinstance(request_id, str) or not request_id.strip():
            raise RPCInvalidParams(
                message="请求ID不能为空",
                field="request_id",
                value=request_id
            )
    
    @staticmethod
    def validate_file_url(file_url: Any):
        """验证文件URL"""
        if not file_url or not isinstance(file_url, str):
            raise RPCInvalidParams(
                message="文件URL不能为空",
                field="file_url",
                value=file_url
            )
        
        # 基础URL格式检查
        if not (file_url.startswith('http://') or file_url.startswith('https://')):
            raise RPCInvalidParams(
                message="文件URL格式无效，必须以http://或https://开头",
                field="file_url",
                value=file_url
            )
    
    @staticmethod
    def validate_workflow_filename_format(filename: str, workflow_id: str, request_id: str, file_type: str = "input"):
        """验证工作流文件名格式"""
        expected_pattern = f"{workflow_id}_{request_id}_{file_type}"
        
        if not filename.startswith(expected_pattern):
            raise RPCInvalidParams(
                message="文件名格式不符合规范",
                field="filename",
                value={
                    "actual": filename,
                    "expected_pattern": f"{expected_pattern}.{{ext}}",
                    "workflow_id": workflow_id,
                    "request_id": request_id,
                    "type": file_type
                }
            )
    
    @staticmethod
    def validate_pydantic_model(params: Dict[str, Any], model_class: Type[BaseModel]) -> BaseModel:
        """使用Pydantic模型验证参数"""
        try:
            return model_class(**params)
        except ValidationError as e:
            errors = []
            for error in e.errors():
                field = ".".join(str(x) for x in error["loc"])
                errors.append(f"{field}: {error['msg']}")
            
            raise RPCInvalidParams(
                message=f"参数验证失败: {'; '.join(errors)}",
                field="validation",
                value=errors
            )
    
    @staticmethod
    def validate_positive_integer(value: Any, field_name: str, max_value: Optional[int] = None) -> None:
        """验证正整数"""
        if not isinstance(value, int) or value <= 0:
            raise RPCInvalidParams(
                message=f"{field_name}必须是正整数",
                field=field_name,
                value=value
            )
        
        if max_value and value > max_value:
            raise RPCInvalidParams(
                message=f"{field_name}不能超过{max_value}",
                field=field_name,
                value=value
            )
    
    @staticmethod
    def validate_string_length(value: Any, field_name: str, min_length: int = 0, max_length: int = 1000) -> None:
        """验证字符串长度"""
        if not isinstance(value, str):
            raise RPCInvalidParams(
                message=f"{field_name}必须是字符串",
                field=field_name,
                value=value
            )
        
        if len(value) < min_length:
            raise RPCInvalidParams(
                message=f"{field_name}长度不能少于{min_length}字符",
                field=field_name,
                value=value
            )
        
        if len(value) > max_length:
            raise RPCInvalidParams(
                message=f"{field_name}长度不能超过{max_length}字符",
                field=field_name,
                value=value
            )
    
    @staticmethod
    def validate_numeric_range(value: Any, field_name: str, min_value: Optional[float] = None, max_value: Optional[float] = None) -> None:
        """验证数值范围"""
        if not isinstance(value, (int, float)):
            raise RPCInvalidParams(
                message=f"{field_name}必须是数值",
                field=field_name,
                value=value
            )
        
        if min_value is not None and value < min_value:
            raise RPCInvalidParams(
                message=f"{field_name}不能小于{min_value}",
                field=field_name,
                value=value
            )
        
        if max_value is not None and value > max_value:
            raise RPCInvalidParams(
                message=f"{field_name}不能大于{max_value}",
                field=field_name,
                value=value
            )
    
    @staticmethod
    def validate_workflow_params(params: Dict[str, Any]) -> None:
        """验证工作流参数字典"""
        if not isinstance(params, dict):
            raise RPCInvalidParams(
                message="工作流参数必须是字典类型",
                field="params",
                value=params
            )
        
        # 限制参数数量
        if len(params) > 50:
            raise RPCInvalidParams(
                message="工作流参数数量不能超过50个",
                field="params",
                value=len(params)
            )
        
        # 验证参数键名
        for key in params.keys():
            if not isinstance(key, str) or len(key) > 100:
                raise RPCInvalidParams(
                    message="参数键名必须是字符串且长度不超过100字符",
                    field=f"params.{key}",
                    value=key
                )