"""URL-шаблоны для аутентификации, регистрации и управления контактами."""

from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import (RegisterAccountView, ConfirmAccountView, LoginAccountView,
                    AccountDetailsView, ContactDetailView)


router = DefaultRouter()
router.register('contacts', ContactDetailView, basename='contacts')

urlpatterns = [
    path('register', RegisterAccountView.as_view()),
    path('register/confirm', ConfirmAccountView.as_view()),
    path('login', LoginAccountView.as_view()),
    path('details', AccountDetailsView.as_view()),
] + router.urls