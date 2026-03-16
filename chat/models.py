from django.db import models
from django.conf import settings
from jobs.models import Application

User = settings.AUTH_USER_MODEL

class ChatRoom(models.Model):

    application = models.OneToOneField(Application, on_delete=models.CASCADE)

    client = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "client_rooms")
  
    freelancer = models.ForeignKey(User, on_delete = models.CASCADE, related_name = "freelancer_rooms")

    created_at = models.DateTimeField(auto_now_add=True) 

class Message(models.Model):
     
    room = models.ForeignKey(ChatRoom, on_delete=models.CASCADE, related_name="messages")

    sender = models.ForeignKey(User, on_delete=models.CASCADE)

    message = models.TextField()

    timestamp = models.DateTimeField(auto_now_add=True)