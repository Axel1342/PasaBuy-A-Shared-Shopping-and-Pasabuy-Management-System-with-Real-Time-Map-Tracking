from django.http import HttpResponse, Http404

def home(request):
    return HttpResponse("<h1>PasaBuy</h1><p>A shared shopping and pasabuy management system with real-time map tracking.</p>")

def about(request):
    return HttpResponse("<h1>About PasaBuy</h1><p>PasaBuy helps people share shopping lists, manage pasabuy requests, and follow the buyer's trip on a live map.</p>")

def detail(request, item_id):
    if item_id > 100:
        raise Http404("Item not found")
    return HttpResponse(f"Item number {item_id}")