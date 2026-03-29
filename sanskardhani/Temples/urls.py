from django.urls import path
from . import views

urlpatterns = [
    path('', views.temples, name='temples'),
    path('<int:id>/', views.temple, name='temple'),
]
