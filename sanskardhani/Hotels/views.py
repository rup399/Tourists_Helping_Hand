from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Hotels

# Create your views here.

def hotels(request):
    
    allobject = Hotels.objects.all()
    context = {
        'allobject' : allobject
    }
    return render(request, "hotel.html", context)

def hotel(request, id):
    
    hotel = Hotels.objects.get(id=id)
    data = {
        'hotel' : hotel
    }
    return render(request, "single_hotel.html", data)
