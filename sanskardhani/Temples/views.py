from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Temples

# Create your views here.

def temples(request):
    
    allobject = Temples.objects.all()
    context = {
        'allobject' : allobject
    }
    return render(request, "temple.html", context)

def temple(request, id):
    
    temple = Temples.objects.get(id=id)
    data = {
        'temple' : temple
    }
    return render(request, "single_temple.html", data)
