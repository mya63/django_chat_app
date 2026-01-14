from django.http import JsonResponse  # [MYA NEW]
from django.views.decorators.csrf import csrf_exempt  # [MYA NEW]
from .models import Chat  # [MYA NEW]

@csrf_exempt  # [MYA NEW] nur für Übung / externes Frontend
def chat_api(request):  # [MYA NEW]
    if request.method == "GET":
        return JsonResponse(load_messages(), safe=False)

    if request.method == "POST":
        return JsonResponse(save_message(request), safe=False)

    return JsonResponse({"error": "Method not allowed"}, status=405)

def load_messages():  # [MYA NEW]
    items = Chat.objects.order_by("created_at")
    data = []
    for m in items:
        data.append({"name": m.name, "message": m.message, "created_at": str(m.created_at)})
    return data

def save_message(request):  # [MYA NEW]
    name = (request.POST.get("name") or "").strip()
    msg = (request.POST.get("message") or "").strip()
    if not name or not msg:
        return {"ok": False, "error": "Name und Message erforderlich"}
    Chat.objects.create(name=name, message=msg)
    return {"ok": True}
