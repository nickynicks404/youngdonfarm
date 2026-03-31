from django.contrib import admin
from .models import Expense, ExpenseCategory, Supplier

admin.site.register(ExpenseCategory)
admin.site.register(Supplier)

@admin.register(Expense)
class ExpenseAdmin(admin.ModelAdmin):
    list_display = ['description', 'category', 'amount', 'date', 'payment_method']
    list_filter = ['category', 'payment_method', 'date']
    search_fields = ['description']
