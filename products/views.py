from django.shortcuts import render, get_object_or_404
from .models import FishProduct

def fish_list(request):
    products = FishProduct.objects.filter(is_available=True).order_by('-created_at')
    return render(request, 'products/fish_list.html', {'products': products})

def fish_detail(request, fish_id):
    fish = get_object_or_404(FishProduct, id=fish_id)
    return render(request, 'products/fish_detail.html', {'fish': fish})