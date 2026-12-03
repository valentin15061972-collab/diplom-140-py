"""Админ-панель для управления заказами и позициями заказов."""

from django.contrib import admin
from .models import Order, OrderItem


class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['id', 'user', 'created_at', 'status', 'contact']
    list_filter = ['status']
    inlines = [OrderItemInline]


admin.site.register(OrderItem)
