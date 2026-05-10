# sales/admin.py

from django.contrib import admin
from .models import Product, Order, OrderItem


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display  = ['name', 'price', 'stock', 'is_active']
    list_filter   = ['is_active']
    search_fields = ['name']
    ordering      = ['name']


class OrderItemInline(admin.TabularInline):
    model         = OrderItem
    extra         = 1
    fields        = ['product', 'quantity', 'unit_price']  # ✅ price → unit_price
    readonly_fields = ['unit_price']                        # ✅ auto-filled by view


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display  = ['pk', 'cashier', 'status', 'created_at']
    list_filter   = ['status']
    search_fields = ['cashier__username', 'notes']
    ordering      = ['-created_at']
    inlines       = [OrderItemInline]