# from django.http import JsonResponse
#
# def model_list(request):
#     """
#     返回模型列表的API端点
#     :param request:
#     :return:
#     """
#     print(request.headers)
#     sample_data = {
#         "models": ["llama", "llava", "deepseek", "qwen"],
#         "status": "success"
#     }
#     return JsonResponse(sample_data)