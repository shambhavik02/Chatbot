from django.db import models

class ChatMessage(models.Model):
    session_id = models.CharField(max_length=100, default='default')
    user_message = models.TextField()
    bot_response = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Msg {self.id}: {self.user_message[:20]}"
    
    class Meta:
        ordering = ['timestamp']
