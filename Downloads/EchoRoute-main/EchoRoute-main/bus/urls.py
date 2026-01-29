from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name="home"),
    path('select/', views.select_bus, name="select"),
    path('track/', views.tracking, name="track"),
    path('command/', views.command, name="command"),
]
