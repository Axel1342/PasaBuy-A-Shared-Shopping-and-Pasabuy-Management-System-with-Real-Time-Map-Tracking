<<<<<<< HEAD
from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>PasaBuy</h1><p>A shared shopping and pasabuy management system with real-time map tracking.</p>")

def about(request):
    return HttpResponse("<h1>About PasaBuy</h1><p>PasaBuy helps people share shopping lists, manage pasabuy requests, and follow the buyer's trip on a live map.</p>")
=======
from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return render(request, 'orders/home.html')

def about(request):
    return render(request, 'orders/about.html')

>>>>>>> fe3845d (Add parameterized item detail URL)
def detail(request, item_id):
    return HttpResponse(f"Item number {item_id}")