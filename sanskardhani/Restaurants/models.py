from django.db import models

# Create your models here.

class Restaurants(models.Model):
    restaurant_name = models.CharField(max_length=100, blank=False)
    location = models.CharField(max_length=250, blank=False)
    description = models.TextField(max_length=1000, blank=False)
    opening_time = models.CharField(max_length=10, blank=True)
    closing_time = models.CharField(max_length=10, blank=True)
    contact = models.CharField(max_length=12, blank=True)
    restaurant_pictures1 = models.ImageField(upload_to='Restaurants', blank=False)
    restaurant_pictures2 = models.ImageField(upload_to='Restaurants', blank=True)
    restaurant_pictures3 = models.ImageField(upload_to='Restaurants', blank=True)
    restaurant_pictures4 = models.ImageField(upload_to='Restaurants', blank=True)
    restaurant_pictures5 = models.ImageField(upload_to='Restaurants', blank=True)
    restaurant_pictures6 = models.ImageField(upload_to='Restaurants', blank=True)
    restaurant_pictures7 = models.ImageField(upload_to='Restaurants', blank=True)
    restaurant_pictures8 = models.ImageField(upload_to='Restaurants', blank=True)

    
    class Meta:
        verbose_name = 'Restaurants'
        verbose_name_plural = 'Restaurants'
    
    def __str__(self):
        return self.restaurant_name

    def __str__(self):
        return self.location
