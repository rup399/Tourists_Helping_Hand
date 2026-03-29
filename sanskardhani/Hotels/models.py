from django.db import models

# Create your models here.

class Hotels(models.Model):
    hotel_name = models.CharField(max_length=100, blank=False)
    location = models.CharField(max_length=250, blank=False)
    description = models.TextField(max_length=1000, blank=False)
    check_in_time = models.CharField(max_length=10, blank=True)
    check_out_time = models.CharField(max_length=10, blank=True)
    contact1 = models.CharField(max_length=12, blank=True)
    contact2 = models.CharField(max_length=12, blank=True)
    hotel_pictures1 = models.ImageField(upload_to='Hotels', blank=False)
    hotel_pictures2 = models.ImageField(upload_to='Hotels', blank=True)
    hotel_pictures3 = models.ImageField(upload_to='Hotels', blank=True)
    hotel_pictures4 = models.ImageField(upload_to='Hotels', blank=True)
    hotel_pictures5 = models.ImageField(upload_to='Hotels', blank=True)
    hotel_pictures6 = models.ImageField(upload_to='Hotels', blank=True)
    hotel_pictures7 = models.ImageField(upload_to='Hotels', blank=True)
    hotel_pictures8 = models.ImageField(upload_to='Hotels', blank=True)

    
    class Meta:
        verbose_name = 'Hotels'
        verbose_name_plural = 'Hotels'
    
    def __str__(self):
        return self.hotel_name

    def __str__(self):
        return self.location
