from django.urls import path
from . import views

urlpatterns = [
    path('', views.tourismplaces, name='tourismplaces'),
    path('<int:id>/', views.places, name='places'),
]
