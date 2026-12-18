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

def contact(request):
    members = [
        {
            'name': 'Juan Carlos Manuel',
            'role': 'Frontend Developer',
            'email': 'mjcmanuel@tip.edu.ph'
        },
        {
            'name': 'Yuri Franz Mangaron',
            'role': 'Backend Developer',
            'email': 'mfymangaron@tip.edu.ph'
        },
        {
            'name': 'Joshua Aaron Magbanua',
            'role': 'Lead Documentarist',
            'email': 'mjamagbanua@tip.edu.ph'
        },
    ]

    return render(request, 'orders/contact.html', {
        'members': members
    })