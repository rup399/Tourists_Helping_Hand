from django.contrib import admin
from .models import TourismPlaces

# Register your models here.

class TourismPlacesAdmin(admin.ModelAdmin):
    
    list_display = ('place_name', 'location')

admin.site.register(TourismPlaces, TourismPlacesAdmin)
