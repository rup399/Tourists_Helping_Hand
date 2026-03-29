from django.contrib import admin
from .models import Restaurants

# Register your models here.

class RestaurantsAdmin(admin.ModelAdmin):
    
    list_display = ('restaurant_name', 'location')

admin.site.register(Restaurants, RestaurantsAdmin)
