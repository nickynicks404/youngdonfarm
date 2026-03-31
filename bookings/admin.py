from django.contrib import admin
from .models import Booking

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone', 'service', 'preferred_date', 'status', 'created_at']
    list_editable = ['status']
    list_filter = ['service', 'status']
