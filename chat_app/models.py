from django.db import models

class Chat(models.Model):
    name = models.CharField(max_length=30)  # [MYA NEW]
    message = models.TextField()            # [MYA NEW]
    created_at = models.DateTimeField(auto_now_add=True)  # [MYA NEW]
