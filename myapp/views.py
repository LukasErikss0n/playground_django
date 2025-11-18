from django.shortcuts import render, HttpResponse
from .models import TodoItem
# Create your views here.
def home(request):
    context = {
        "username": "Student",
        "message": None,
    }

    if request.method == "POST":
        message = request.POST.get("message")
        context["message"] = message

    return render(request, "home.html", context)
