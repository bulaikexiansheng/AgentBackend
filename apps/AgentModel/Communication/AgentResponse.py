import json
from dataclasses import dataclass, asdict
from enum import Enum
from typing import Optional, Any


class AgentResponseCode(Enum):
    """
    查询模型状态码
    """
    QUERY_SUCCESS = 200
    QUERY_FAILED = 400

    """
    加载模型状态码
    """
    LOAD_SUCCESS = 201
    LOAD_FAILED = 401

    """
    切换模型状态码
    """
    CHANGE_SUCCESS = 202
    CHANGE_FAILED = 402

    """
    释放模型状态码
    """
    RELEASE_SUCCESS = 203
    RELEASE_FAILED = 403

    """
    请求模型状态码
    """
    PROMPT_SUCCESS = 204
    PROMPT_FAILED = 404

    _MAP = {
        CHANGE_SUCCESS: 'CHANGE_SUCCESS',
        CHANGE_FAILED: 'CHANGE_FAILED',
        RELEASE_SUCCESS: 'RELEASE_SUCCESS',
        RELEASE_FAILED: 'RELEASE_FAILED',
        LOAD_SUCCESS: 'LOAD_SUCCESS',
        LOAD_FAILED: 'LOAD_FAILED',
        QUERY_FAILED: 'QUERY_FAILED',
        QUERY_SUCCESS: 'QUERY_SUCCESS',
        PROMPT_SUCCESS: 'PROMPT_SUCCESS',
        PROMPT_FAILED: 'PROMPT_FAILED'
    }

    @staticmethod
    def code_to_content(cls, code):
        return cls._MAP[code]

@dataclass
class AgentResponse(object):
    """基础响应类"""
    code: AgentResponseCode
    content: str
    data: Optional[Any] = None

    def to_dict(self):
        return asdict(self)

    def to_json(self):
        return json.dumps(self.to_dict(), ensure_ascii=False)



def create_response(code: AgentResponseCode, content: str, data: Any = None) -> AgentResponse:
    """
    创建response
    :param content:
    :param code:
    :param data:
    :return:
    """
    return AgentResponse(code=code, content=content, data=data)


def create_query_model_list_response(model_data) -> dict:
    """
    创建模型列表响应
    :return: 包含模型列表的Response对象
    """
    code = AgentResponseCode.QUERY_FAILED
    if model_data is not None:
        code = AgentResponseCode.QUERY_SUCCESS

    return create_response(
        code=code,
        content=AgentResponseCode.code_to_content(code=code),
        data=model_data
    ).to_dict()