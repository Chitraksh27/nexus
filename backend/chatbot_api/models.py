import uuid
from django.db import models
from django.contrib.auth.models import User

class ChatSession(models.Model):
    """Represents a single, continuous conversation session, linked to a specific user."""
    
    id = models.UUIDField(primary_key = True, default = uuid.uuid4, editable = False)
    user = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "chat_sessions")
    created_at = models.DateTimeField(auto_now_add = True)
    
    def __str__(self):
        return f"Session for {self.user.username}"


class Message(models.Model):
    """Represents one message in a ChatSession, sent by either the 'human' or the 'ai'."""
    
    SENDER_CHOICES = [
        ('human', 'Human'),
        ('ai', 'AI'),
    ]
    
    session = models.ForeignKey(ChatSession, on_delete = models.CASCADE, related_name = "messages")
    sender = models.CharField(max_length = 10, choices = SENDER_CHOICES)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add = True)
    
    class Meta:
        ordering = ['created_at']
        
    def __str__(self):
        return f"{self.sender.capitalize()}: {self.content[:50]}..."