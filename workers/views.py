from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from datetime import date
from .models import Worker, Attendance, Payroll

@login_required
def worker_list(request):
    workers = Worker.objects.filter(status='active').select_related('role')
    return render(request, 'workers/list.html', {'workers': workers})

@login_required
def worker_detail(request, pk):
    worker = get_object_or_404(Worker, pk=pk)
    attendance = worker.attendance.all()[:30]
    payroll = worker.payroll.all()[:12]
    return render(request, 'workers/detail.html', {'worker': worker, 'attendance': attendance, 'payroll': payroll})

@login_required
def mark_attendance(request):
    today = date.today()
    workers = Worker.objects.filter(status='active')
    attendance_today = {a.worker_id: a for a in Attendance.objects.filter(date=today)}
    if request.method == 'POST':
        for worker in workers:
            status = request.POST.get(f'status_{worker.pk}', 'absent')
            Attendance.objects.update_or_create(
                worker=worker, date=today,
                defaults={'status': status}
            )
        messages.success(request, f'Attendance marked for {today}.')
        return redirect('worker_list')
    return render(request, 'workers/attendance.html', {
        'workers': workers, 'today': today, 'attendance_today': attendance_today
    })
