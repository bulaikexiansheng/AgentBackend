# apps/Blob/urls.py
from django.urls import path
from . import views
from .views import LoadModelView

urlpatterns = [
    path('get_model_list/', views.model_list),
    path('load/', LoadModelView.as_view()),
]