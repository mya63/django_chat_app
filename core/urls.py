from django.contrib import admin
from django.urls import path, include  # [MYA NEW]

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("chat_app.urls")),  # [MYA NEW]
]
