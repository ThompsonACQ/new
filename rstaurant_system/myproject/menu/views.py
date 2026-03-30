from django.shortcuts import render, redirect
from .models import MenuItem
from orders.models import Order

def menu_list(request):
    if request.method == 'POST':
        # Get the list of selected MenuItem IDs from the checkboxes in the form
        selected_item_ids = request.POST.getlist('items')
        
        if selected_item_ids:
            new_order = Order.objects.create()
            new_order.items.set(selected_item_ids)
            return redirect('orders:order_list')

    items = MenuItem.objects.all()
    return render(request, 'menu/menu_list.html', {'items': items})