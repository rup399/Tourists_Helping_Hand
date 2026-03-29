from django.contrib import admin
from .models import Temples

# Register your models here.

class TemplesAdmin(admin.ModelAdmin):
    
    list_display = ('temple_name', 'location')

admin.site.register(Temples, TemplesAdmin)
