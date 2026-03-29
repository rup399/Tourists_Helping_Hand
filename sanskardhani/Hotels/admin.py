from django.contrib import admin
from .models import Hotels

# Register your models here.

class HotelsAdmin(admin.ModelAdmin):
    
    list_display = ('hotel_name', 'location')

admin.site.register(Hotels, HotelsAdmin)



