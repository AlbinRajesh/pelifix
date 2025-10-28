from django.urls import path
from core import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/recommend/', views.recommend_api, name='recommend_api'),
]
