"""URL-шаблоны для аутентификации, регистрации и управления контактами."""

from django.urls import path
from rest_framework import routers
from .views import (RegisterAccountView, ConfirmAccountView, LoginAccountView,
                    AccountDetailsView, ContactDetailView)


router = routers.DefaultRouter()
router.register(r'contacts', ContactDetailView)


urlpatterns = [
    path('register', RegisterAccountView.as_view()),
    path('register/confirm', ConfirmAccountView.as_view()),
    path('login', LoginAccountView.as_view()),
    path('details', AccountDetailsView.as_view()),
] + router.urls
