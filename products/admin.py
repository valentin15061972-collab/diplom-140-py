"""Админ-панель для управления товарами, магазинами и категориями."""

from django.contrib import admin
from .models import (
    Shop, Category, Product, ProductInfo, Parameter, ProductParameter
)


admin.site.register(Shop)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(ProductInfo)
admin.site.register(Parameter)
admin.site.register(ProductParameter)
