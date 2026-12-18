from django.shortcuts import render
from django.http import HttpResponse, Http404

def home(request):
    return render(request, 'orders/home.html')

def about(request):
    return render(request, 'orders/about.html')

def detail(request, item_id):
    if item_id > 100:
        raise Http404("Item not found")
    return HttpResponse(f"Item number {item_id}")