from django.shortcuts import render, get_object_or_404
from .models import Cow, Breed

def cow_list(request):
    cows = Cow.objects.filter(is_available=True)
    breeds = Breed.objects.all()
    
    breed_filter = request.GET.get('breed')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    min_milk = request.GET.get('min_milk')

    if breed_filter:
        cows = cows.filter(breed__id=breed_filter)
    if min_price:
        cows = cows.filter(price__gte=min_price)
    if max_price:
        cows = cows.filter(price__lte=max_price)
    if min_milk:
        cows = cows.filter(milk_production_liters__gte=min_milk)

    context = {'cows': cows, 'breeds': breeds,
               'breed_filter': breed_filter, 'min_price': min_price,
               'max_price': max_price, 'min_milk': min_milk}
    return render(request, 'products/list.html', context)

def cow_detail(request, pk):
    cow = get_object_or_404(Cow, pk=pk)
    related = Cow.objects.filter(breed=cow.breed, is_available=True).exclude(pk=pk)[:3]
    return render(request, 'products/detail.html', {'cow': cow, 'related': related})
