from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import InventoryItem, StockMovement

@login_required
def inventory_list(request):
    items = InventoryItem.objects.all()
    low_stock = [i for i in items if i.needs_reorder]
    category = request.GET.get('category')
    if category:
        items = items.filter(category=category)
    return render(request, 'inventory/list.html', {'items': items, 'low_stock': low_stock})

@login_required
def stock_movement(request, item_pk):
    item = get_object_or_404(InventoryItem, pk=item_pk)
    if request.method == 'POST':
        StockMovement.objects.create(
            item=item,
            movement_type=request.POST['movement_type'],
            quantity=request.POST['quantity'],
            unit_cost=request.POST.get('unit_cost') or None,
            reason=request.POST.get('reason', ''),
            date=request.POST['date'],
        )
        messages.success(request, 'Stock updated.')
        return redirect('inventory_list')
    return render(request, 'inventory/movement.html', {'item': item})
