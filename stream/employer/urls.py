from django.urls import path, include
from . import views

app_name='employer'

urlpatterns = [
    path('', views.employer_home, name='home'),
    path('add_vacancy/', views.add_vacancy, name='add_vacancy'),
]