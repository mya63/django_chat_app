from django.urls import path  # [MYA NEW]
from .views import chat_view  # [MYA NEW]

urlpatterns = [
    path("chat/", chat_view, name="chat"),  # [MYA NEW]
]
