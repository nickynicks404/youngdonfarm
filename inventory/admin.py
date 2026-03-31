from django.contrib import admin
from .models import InventoryItem, StockMovement, Unit

admin.site.register(Unit)

@admin.register(InventoryItem)
class InventoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'current_stock', 'reorder_level', 'unit_price', 'needs_reorder']
    list_filter = ['category']

@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ['item', 'movement_type', 'quantity', 'date']
    list_filter = ['movement_type', 'date']
