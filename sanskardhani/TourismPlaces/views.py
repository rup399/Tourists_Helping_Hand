from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import TourismPlaces

# Create your views here.

def tourismplaces(request):
    
    allobject = TourismPlaces.objects.all()
    context = {
        'allobject' : allobject
    }
    return render(request, "tourismplaces.html", context)

def places(request, id):
    
    places = TourismPlaces.objects.get(id=id)
    data = {
        'places' : places
    }
    return render(request, "single_tourism_place.html", data)


