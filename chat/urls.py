from django.urls import path
from .views import ChatAPIView, home_view, chat_view

urlpatterns = [
    path('', home_view, name='home'),
    path('chat/', chat_view, name='chat'),
    path('api/chat/', ChatAPIView.as_view(), name='api-chat'),
]
