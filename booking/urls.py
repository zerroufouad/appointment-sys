from django.urls import path
from .views import get_appointments

urlpatterns = [
    path('appointments/', get_appointments),
]