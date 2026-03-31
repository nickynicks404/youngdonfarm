from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from datetime import date, timedelta
from .models import Cow, Breed, MilkRecord, HealthRecord, BreedingRecord

@login_required
def cow_list(request):
    cows = Cow.objects.filter(is_active=True).select_related('breed')
    health_filter = request.GET.get('health')
    breed_filter = request.GET.get('breed')
    if health_filter:
        cows = cows.filter(health_status=health_filter)
    if breed_filter:
        cows = cows.filter(breed__id=breed_filter)
    breeds = Breed.objects.all()
    return render(request, 'livestock/cow_list.html', {'cows': cows, 'breeds': breeds})

@login_required
def cow_detail(request, pk):
    cow = get_object_or_404(Cow, pk=pk)
    milk_records = cow.milk_records.all()[:30]
    health_records = cow.health_records.all()[:10]
    breeding_records = cow.breeding_records.all()[:5]
    total_milk_month = cow.milk_records.filter(
        date__gte=date.today().replace(day=1)
    ).aggregate(total=Sum('morning_liters') + Sum('evening_liters'))['total'] or 0
    return render(request, 'livestock/cow_detail.html', {
        'cow': cow, 'milk_records': milk_records,
        'health_records': health_records, 'breeding_records': breeding_records,
        'total_milk_month': total_milk_month,
    })

@login_required
def add_milk_record(request, cow_pk):
    cow = get_object_or_404(Cow, pk=cow_pk)
    if request.method == 'POST':
        MilkRecord.objects.update_or_create(
            cow=cow, date=request.POST['date'],
            defaults={
                'morning_liters': request.POST.get('morning_liters', 0),
                'evening_liters': request.POST.get('evening_liters', 0),
                'recorded_by': request.POST.get('recorded_by', ''),
            }
        )
        messages.success(request, 'Milk record saved.')
        return redirect('livestock_cow_detail', pk=cow.pk)
    return render(request, 'livestock/add_milk.html', {'cow': cow})

@login_required
def milk_dashboard(request):
    today = date.today()
    week_ago = today - timedelta(days=7)
    records = MilkRecord.objects.filter(date__gte=week_ago).select_related('cow')
    daily_totals = {}
    for r in records:
        d = str(r.date)
        daily_totals[d] = daily_totals.get(d, 0) + float(r.total_liters)
    cows = Cow.objects.filter(is_active=True, gender='F')
    return render(request, 'livestock/milk_dashboard.html', {
        'records': records, 'daily_totals': daily_totals, 'cows': cows, 'today': today,
    })
