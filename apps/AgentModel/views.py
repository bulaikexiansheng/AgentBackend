import json

from django.http import JsonResponse
from django.views import View
from django.views.decorators.csrf import csrf_exempt

from django.utils.decorators import method_decorator
import logging

from apps.AgentModel.Communication.AgentResponse import create_query_model_list_response


# Create your views here.
def query_model_list(request):
    """
    返回模型列表的API端点
    :param request:
    :return:
    """
    model_data = [
        {
            "model_name": "llama",
            "model_id": "transformer",  # 修正了字段名中的空格
            "version": "1.0",
            "description": "图像分析"
        }
    ]
    return JsonResponse(
        create_query_model_list_response(model_data)
    )

@method_decorator(csrf_exempt, name='dispatch')
class LoadModelView(View):
    """
    模型加载API视图类
    """

    def post(self, request):
        """
        处理模型加载请求
        :param request: Django请求对象
        :return: JsonResponse
        """
        try:
            # 1. 验证和解析请求数据
            config = self._parse_request(request)

            # 2. 执行业务逻辑
            state, message = self._execute_model(config)

            # 3. 构建成功响应
            return JsonResponse({
                "response_code": state,
                "response_message": message,
                "data": {
                    "model_id": config.get('model_id'),
                    "progress": 100
                }
            }, status=200)

        except json.JSONDecodeError:
            logging.error("Invalid JSON data")
            return self._error_response(400, "Invalid JSON format")
        except KeyError as e:
            logging.error(f"Missing required field: {str(e)}")
            return self._error_response(400, f"Missing required field: {str(e)}")
        except Exception as e:
            logging.exception("Model loading failed")
            return self._error_response(500, f"Server error: {str(e)}")

    def _parse_request(self, request):
        """解析和验证请求数据"""
        if not request.body:
            raise ValueError("Empty request body")

        json_str = request.body.decode('utf-8')
        data = json.loads(json_str)


        # 必需字段验证
        required_fields = ['model_name', 'model_id', "version"]
        for field in required_fields:
            if field not in data:
                raise KeyError(field)

        return {
            'model_id': data.get('model_id', ""),
            'model_name': data.get('model_name', ""),
            'version': data.get('version', {})
        }

    def _execute_model(self, config):
        """执行业务逻辑"""
        # 这里替换为实际的模型加载逻辑
        # 示例伪代码：
        # model = load_model(config['model_id'], config['model_version'])
        # result = model.predict(config['params'])

        if config['model_id'] == "demo":
            return 200, "success"
        else:
            return 500, "Model not found"

    def _error_response(self, code, message):
        """构建错误响应"""
        return JsonResponse({
            "response_code": code,
            "response_message": message,
            "data": None
        }, status=code)

@method_decorator(csrf_exempt, name='dispatch')
class ChangeModelView(View):
    """
    模型加载API视图类
    """

    def post(self, request):
        """
        处理模型加载请求
        :param request: Django请求对象
        :return: JsonResponse
        """
        try:
            # 1. 验证和解析请求数据
            config = self._parse_request(request)

            # 2. 执行业务逻辑
            state, message = self._execute_model(config)

            # 3. 构建成功响应
            return JsonResponse({
                "response_code": state,
                "response_message": message,
                "data": {
                    "model_id": config.get('model_id'),
                    "progress": 100
                }
            }, status=200)

        except json.JSONDecodeError:
            logging.error("Invalid JSON data")
            return self._error_response(400, "Invalid JSON format")
        except KeyError as e:
            logging.error(f"Missing required field: {str(e)}")
            return self._error_response(400, f"Missing required field: {str(e)}")
        except Exception as e:
            logging.exception("Model loading failed")
            return self._error_response(500, f"Server error: {str(e)}")

    def _parse_request(self, request):
        """解析和验证请求数据"""
        if not request.body:
            raise ValueError("Empty request body")

        json_str = request.body.decode('utf-8')
        data = json.loads(json_str)


        # 必需字段验证
        required_fields = ['model_name', 'model_id', "version"]
        for field in required_fields:
            if field not in data:
                raise KeyError(field)

        return {
            'model_id': data.get('model_id', ""),
            'model_name': data.get('model_name', ""),
            'version': data.get('version', {})
        }

    def _execute_model(self, config):
        """执行业务逻辑"""
        # 这里替换为实际的模型加载逻辑
        # 示例伪代码：
        # model = load_model(config['model_id'], config['model_version'])
        # result = model.predict(config['params'])

        if config['model_id'] == "demo":
            return 200, "success"
        else:
            return 500, "Model not found"

    def _error_response(self, code, message):
        """构建错误响应"""
        return JsonResponse({
            "response_code": code,
            "response_message": message,
            "data": None
        }, status=code)

@method_decorator(csrf_exempt, name='dispatch')
class ReleaseModelView(View):
    """
    模型加载API视图类
    """

    def post(self, request):
        """
        处理模型加载请求
        :param request: Django请求对象
        :return: JsonResponse
        """
        try:
            # 1. 验证和解析请求数据
            config = self._parse_request(request)

            # 2. 执行业务逻辑
            state, message = self._execute_model(config)

            # 3. 构建成功响应
            return JsonResponse({
                "response_code": state,
                "response_message": message,
                "data": {
                    "model_id": config.get('model_id'),
                    "progress": 100
                }
            }, status=200)

        except json.JSONDecodeError:
            logging.error("Invalid JSON data")
            return self._error_response(400, "Invalid JSON format")
        except KeyError as e:
            logging.error(f"Missing required field: {str(e)}")
            return self._error_response(400, f"Missing required field: {str(e)}")
        except Exception as e:
            logging.exception("Model loading failed")
            return self._error_response(500, f"Server error: {str(e)}")

    def _parse_request(self, request):
        """解析和验证请求数据"""
        if not request.body:
            raise ValueError("Empty request body")

        json_str = request.body.decode('utf-8')
        data = json.loads(json_str)


        # 必需字段验证
        required_fields = ['model_name', 'model_id', "version"]
        for field in required_fields:
            if field not in data:
                raise KeyError(field)

        return {
            'model_id': data.get('model_id', ""),
            'model_name': data.get('model_name', ""),
            'version': data.get('version', {})
        }

    def _execute_model(self, config):
        """执行业务逻辑"""
        # 这里替换为实际的模型加载逻辑
        # 示例伪代码：
        # model = load_model(config['model_id'], config['model_version'])
        # result = model.predict(config['params'])

        if config['model_id'] == "demo":
            return 200, "success"
        else:
            return 500, "Model not found"

    def _error_response(self, code, message):
        """构建错误响应"""
        return JsonResponse({
            "response_code": code,
            "response_message": message,
            "data": None
        }, status=code)