from django.urls import path
from . import views

urlpatterns = [
    path('', views.blood_list, name='blood_list'),
]
