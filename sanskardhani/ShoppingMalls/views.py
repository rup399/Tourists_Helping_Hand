from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import ShoppingMalls

# Create your views here.

def shoppingmalls(request):
    allobject = ShoppingMalls.objects.all()
    context = {
        'allobject' : allobject
    }
    return render(request, "shoppingmall.html", context)

def shoppingmall(request, id):
    
    shoppingmall = ShoppingMalls.objects.get(id=id)
    data = {
        'shoppingmall' : shoppingmall
    }
    return render(request, "single_shopping_mall.html", data)

