from django.urls import path  # [MYA FIX]
from .api_views import chat_api  # [MYA FIX]

urlpatterns = [
    path("api/chat/", chat_api, name="chat_api"),  # [MYA FIX]
]
