# apps/Blob/urls.py
from django.urls import path
from . import views
from .views import LoadModelView, ChangeModelView, ReleaseModelView

urlpatterns = [
    path('query/', views.query_model_list),
    path('load/', LoadModelView.as_view()),
    path('change/', ChangeModelView.as_view()),
    path('release/', ReleaseModelView.as_view()),
]