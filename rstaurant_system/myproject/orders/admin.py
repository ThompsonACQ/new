from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'created_at', 'total_price')
    list_filter = ('created_at',)
    filter_horizontal = ('items',)
    readonly_fields = ('total_price',)
    ordering = ('-created_at',)