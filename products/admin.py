from django.contrib import admin
from .models import Cow, Breed

@admin.register(Breed)
class BreedAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Cow)
class CowAdmin(admin.ModelAdmin):
    list_display = ['tag_number', 'breed', 'gender', 'price', 'milk_production_liters', 'status', 'is_featured']
    list_editable = ['status', 'is_featured']
    list_filter = ['breed', 'gender', 'status']
    search_fields = ['tag_number', 'name']
