from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse
from .models import Appointments

def get_appointments(request):
    data = list(Appointments.objects.all().values())
    return JsonResponse(data, safe=False)