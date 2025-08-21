from django.urls import path, include
from . import views

app_name = 'worker'

urlpatterns = [
    path('', views.worker_home, name='home'),
]