from django.urls import path
from . import views

urlpatterns = [
    path('', views.restaurants, name='restaurants'),
    path('<int:id>/', views.restaurant, name='restaurant'),
]
