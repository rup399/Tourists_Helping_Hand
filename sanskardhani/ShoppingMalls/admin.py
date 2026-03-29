from django.contrib import admin
from .models import ShoppingMalls

# Register your models here.

class ShoppingMallsAdmin(admin.ModelAdmin):
    
    list_display = ('mall_name', 'location')

admin.site.register(ShoppingMalls, ShoppingMallsAdmin)

