from django.contrib import admin
from .models import Service

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'service_type', 'price_label', 'is_active', 'order']
    list_editable = ['is_active', 'order']
