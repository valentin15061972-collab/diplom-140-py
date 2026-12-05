"""URL-шаблоны для работы с товарами, магазинами и категориями."""

from django.urls import path
from .views import (
    ShopListView,
    CategoryListView,
    ProductListView,
    ProductDetailView,
    ProductImportView,
)

urlpatterns = [
    path("shops", ShopListView.as_view()),
    path("categories", CategoryListView.as_view()),
    path("list_prods", ProductListView.as_view()),
    path("<int:pk>", ProductDetailView.as_view()),
    path("importer", ProductImportView.as_view()),
]
