from django.shortcuts import render, HttpResponse
from .models import TodoItem
# Create your views here.

def login_view(request):
    return render(request, 'myapp/login.html')

def home_view(request):
    return render(request, 'myapp/home.html')