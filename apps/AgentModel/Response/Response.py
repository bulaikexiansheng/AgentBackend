import json
from dataclasses import dataclass, asdict
from typing import Optional, Any


@dataclass
class Response(object):
    """基础响应类"""
    code: int
    message: str
    data: Optional[Any] = None

    def to_dict(self):
        return asdict(self)

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)



def create_response(code: int, message: str, data: Any = None) -> Response:
    """
    创建response
    :param code:
    :param message:
    :param data:
    :return:
    """
    return Response(code=code, message=message, data=data)


def create_model_list_response():
    """
    创建模型列表响应
    :return: 包含模型列表的Response对象
    """
    model_data = [
        {
            "model_name": "llama",
            "model_id": "transformer",  # 修正了字段名中的空格
            "version": "1.0",
            "description": "图像分析"
        }
    ]

    return create_response(
        code=200,
        message="success",
        data=model_data
    )