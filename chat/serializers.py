from rest_framework import serializers
from .models import ChatMessage

class ChatMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatMessage
        fields = ['id', 'session_id', 'user_message', 'bot_response', 'timestamp']
        read_only_fields = ['id', 'bot_response', 'timestamp']
