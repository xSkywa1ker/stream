from django.urls import path, include
from . import views

app_name='employer'

urlpatterns = [
    path('', views.employer_home, name='home'),
]