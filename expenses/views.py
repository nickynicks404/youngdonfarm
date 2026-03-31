from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from datetime import date
from .models import Expense, ExpenseCategory, Supplier

@login_required
def expense_list(request):
    expenses = Expense.objects.all().select_related('category', 'supplier')
    month = request.GET.get('month', date.today().strftime('%Y-%m'))
    if month:
        year, mo = month.split('-')
        expenses = expenses.filter(date__year=year, date__month=mo)
    total = expenses.aggregate(total=Sum('amount'))['total'] or 0
    by_category = expenses.values('category__name').annotate(total=Sum('amount')).order_by('-total')
    categories = ExpenseCategory.objects.all()
    return render(request, 'expenses/list.html', {
        'expenses': expenses, 'total': total,
        'by_category': by_category, 'month': month, 'categories': categories,
    })

@login_required
def expense_create(request):
    if request.method == 'POST':
        Expense.objects.create(
            category_id=request.POST.get('category'),
            supplier_id=request.POST.get('supplier') or None,
            description=request.POST['description'],
            amount=request.POST['amount'],
            date=request.POST['date'],
            payment_method=request.POST.get('payment_method', 'cash'),
            reference=request.POST.get('reference', ''),
            notes=request.POST.get('notes', ''),
        )
        messages.success(request, 'Expense recorded.')
        return redirect('expense_list')
    categories = ExpenseCategory.objects.all()
    suppliers = Supplier.objects.all()
    return render(request, 'expenses/form.html', {'categories': categories, 'suppliers': suppliers})
