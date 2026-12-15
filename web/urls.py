from django.contrib import admin
from django.urls import path
from web import views

urlpatterns = [
    path('', views.home, name='home'),
    path('api/health', views.health_check, name='health_check'),
]