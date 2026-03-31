from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Booking

def booking_create(request):
    service_pre = request.GET.get('service', '')
    if request.method == 'POST':
        Booking.objects.create(
            name=request.POST['name'],
            phone=request.POST['phone'],
            email=request.POST.get('email', ''),
            service=request.POST['service'],
            preferred_date=request.POST['preferred_date'],
            number_of_people=request.POST.get('number_of_people', 1),
            notes=request.POST.get('notes', ''),
        )
        messages.success(request, '✅ Booking submitted! We will confirm via phone shortly.')
        return redirect('booking_success')
    return render(request, 'bookings/form.html', {'service_pre': service_pre})

def booking_success(request):
    return render(request, 'bookings/success.html')
