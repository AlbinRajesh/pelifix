from django.urls import path
from django.shortcuts import render
from .views import RecommendView

def home(request):
    return render(request, 'home.html')

urlpatterns = [
    path('', home, name='home'),
    path('recommend/', RecommendView.as_view(), name='recommend-movie'),
]
