from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum, Count
from datetime import date, timedelta
from .models import Task, MilkingSession, FarmReport
from livestock.models import Cow, MilkRecord
from workers.models import Worker, Attendance
from expenses.models import Expense
from inventory.models import InventoryItem
from bookings.models import Booking

@login_required
def dashboard(request):
    today = date.today()
    month_start = today.replace(day=1)
    week_ago = today - timedelta(days=7)

    # Livestock stats
    total_cows = Cow.objects.filter(is_active=True).count()
    healthy_cows = Cow.objects.filter(is_active=True, health_status='healthy').count()
    sick_cows = Cow.objects.filter(is_active=True, health_status='sick').count()

    # Milk stats
    today_milk = MilkRecord.objects.filter(date=today).aggregate(
        total=Sum('morning_liters') + Sum('evening_liters'))['total'] or 0
    month_milk = MilkRecord.objects.filter(date__gte=month_start).aggregate(
        total=Sum('morning_liters') + Sum('evening_liters'))['total'] or 0

    # Worker stats
    total_workers = Worker.objects.filter(status='active').count()
    present_today = Attendance.objects.filter(date=today, status='present').count()

    # Finance stats
    month_expenses = Expense.objects.filter(date__gte=month_start).aggregate(
        total=Sum('amount'))['total'] or 0

    # Inventory alerts
    all_items = InventoryItem.objects.all()
    low_stock_count = sum(1 for i in all_items if i.needs_reorder)

    # Recent bookings
    recent_bookings = Booking.objects.filter(status='pending')[:5]

    # Tasks
    pending_tasks = Task.objects.filter(status__in=['pending','in_progress'])[:5]

    # Milk trend (last 7 days)
    milk_trend = []
    for i in range(6, -1, -1):
        d = today - timedelta(days=i)
        total = MilkRecord.objects.filter(date=d).aggregate(
            t=Sum('morning_liters') + Sum('evening_liters'))['t'] or 0
        milk_trend.append({'date': d.strftime('%a'), 'total': float(total)})

    context = {
        'today': today,
        'total_cows': total_cows,
        'healthy_cows': healthy_cows,
        'sick_cows': sick_cows,
        'today_milk': today_milk,
        'month_milk': month_milk,
        'total_workers': total_workers,
        'present_today': present_today,
        'month_expenses': month_expenses,
        'low_stock_count': low_stock_count,
        'recent_bookings': recent_bookings,
        'pending_tasks': pending_tasks,
        'milk_trend': milk_trend,
    }
    return render(request, 'farm_operations/dashboard.html', context)

@login_required
def task_list(request):
    tasks = Task.objects.all()
    status_filter = request.GET.get('status')
    if status_filter:
        tasks = tasks.filter(status=status_filter)
    return render(request, 'farm_operations/tasks.html', {'tasks': tasks})

@login_required
def add_task(request):
    if request.method == 'POST':
        Task.objects.create(
            title=request.POST['title'],
            description=request.POST.get('description',''),
            assigned_to=request.POST.get('assigned_to',''),
            priority=request.POST.get('priority','medium'),
            due_date=request.POST.get('due_date') or None,
        )
        messages.success(request, 'Task added.')
        return redirect('task_list')
    from workers.models import Worker
    workers = Worker.objects.filter(status='active')
    return render(request, 'farm_operations/add_task.html', {'workers': workers})
