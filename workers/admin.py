from django.contrib import admin
from .models import Role, Worker, Attendance, Payroll

admin.site.register(Role)

@admin.register(Worker)
class WorkerAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'role', 'phone', 'status', 'salary', 'date_joined']
    list_filter = ['status', 'role']
    search_fields = ['first_name', 'last_name', 'phone', 'id_number']

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['worker', 'date', 'status', 'time_in', 'time_out']
    list_filter = ['date', 'status']

@admin.register(Payroll)
class PayrollAdmin(admin.ModelAdmin):
    list_display = ['worker', 'month', 'year', 'base_salary', 'net_salary', 'is_paid']
    list_editable = ['is_paid']
