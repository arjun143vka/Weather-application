from django.urls import path
from . import views

urlpatterns = [
    path('arjun/', views.get_weather, name='get_weather'),
]
