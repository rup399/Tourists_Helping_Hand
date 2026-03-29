from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Restaurants

# Create your views here.

def restaurants(request):
    
    allobject = Restaurants.objects.all()
    context = {
        'allobject' : allobject
    }
    return render(request, "restaurant.html", context)

def restaurant(request, id):
    
    restaurant = Restaurants.objects.get(id=id)
    data = {
        'restaurant' : restaurant
    }
    return render(request, "single_restaurant.html", data)