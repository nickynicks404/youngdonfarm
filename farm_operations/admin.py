from django.contrib import admin
from .models import Task, FeedingSchedule, MilkingSession, FarmReport

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ['title', 'assigned_to', 'priority', 'status', 'due_date']
    list_editable = ['status', 'priority']
    list_filter = ['status', 'priority']

admin.site.register(FeedingSchedule)
admin.site.register(MilkingSession)
admin.site.register(FarmReport)
