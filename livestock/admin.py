from django.contrib import admin
from .models import Breed, Cow, MilkRecord, HealthRecord, BreedingRecord

@admin.register(Breed)
class BreedAdmin(admin.ModelAdmin):
    list_display = ['name', 'avg_milk_production']

@admin.register(Cow)
class CowAdmin(admin.ModelAdmin):
    list_display = ['tag_number', 'name', 'breed', 'gender', 'health_status', 'is_active']
    list_editable = ['health_status', 'is_active']
    list_filter = ['breed', 'gender', 'health_status']
    search_fields = ['tag_number', 'name']

@admin.register(MilkRecord)
class MilkRecordAdmin(admin.ModelAdmin):
    list_display = ['cow', 'date', 'morning_liters', 'evening_liters', 'total_liters']
    list_filter = ['date']

@admin.register(HealthRecord)
class HealthRecordAdmin(admin.ModelAdmin):
    list_display = ['cow', 'record_type', 'date', 'vet_name', 'cost']

@admin.register(BreedingRecord)
class BreedingRecordAdmin(admin.ModelAdmin):
    list_display = ['cow', 'date', 'method', 'result', 'expected_calving_date']
