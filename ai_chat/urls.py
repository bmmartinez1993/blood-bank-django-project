from django.urls import path
from . import views

urlpatterns = [
    path('', views.chat_page, name='chat'),
    path('get-response/', views.get_ai_response, name='get_ai_response'),
]
