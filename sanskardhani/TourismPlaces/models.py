from django.db import models

# Create your models here.

class TourismPlaces(models.Model):
    place_name = models.CharField(max_length=100, blank=False)
    location = models.CharField(max_length=250, blank=False)
    description = models.TextField(max_length=1000, blank=False)
    place_pictures1 = models.ImageField(upload_to='TourismPlaces', blank=False)
    place_pictures2 = models.ImageField(upload_to='TourismPlaces', blank=True)
    place_pictures3 = models.ImageField(upload_to='TourismPlaces', blank=True)
    place_pictures4 = models.ImageField(upload_to='TourismPlaces', blank=True)
    place_pictures5 = models.ImageField(upload_to='TourismPlaces', blank=True)
    place_pictures6 = models.ImageField(upload_to='TourismPlaces', blank=True)
    place_pictures7 = models.ImageField(upload_to='TourismPlaces', blank=True)
    place_pictures8 = models.ImageField(upload_to='TourismPlaces', blank=True)
    
    
    class Meta:
        verbose_name = 'Tourism Places'
        verbose_name_plural = 'Tourism Places'
    
    def __str__(self):
        return self.place_name

    def __str__(self):
        return self.location
    
