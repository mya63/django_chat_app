from django.shortcuts import render, redirect  # [MYA NEW]
from .models import Chat  # [MYA NEW]

def chat_view(request):  # [MYA NEW]
    if request.method == "POST":
        save_message(request)
        return redirect("chat")

    data = load_messages()
    return render(request, "index.html", data)

def save_message(request):  # [MYA NEW]
    name = (request.POST.get("name") or "").strip()
    msg = (request.POST.get("message") or "").strip()
    if name and msg:
        Chat.objects.create(name=name, message=msg)

def load_messages():  # [MYA NEW]
    items = Chat.objects.order_by("created_at")
    return {"messages": items}
