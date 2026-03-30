from django.shortcuts import render
from .models import Order

def order_list(request):
    orders = Order.objects.prefetch_related('items').all()
    return render(request, 'orders/order_list.html', {'orders': orders})