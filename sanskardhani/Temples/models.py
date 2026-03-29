from django.db import models

# Create your models here.

class Temples(models.Model):
    temple_name = models.CharField(max_length=100, blank=False)
    location = models.CharField(max_length=250, blank=False)
    description = models.TextField(max_length=1000, blank=False)
    temple_pictures1 = models.ImageField(upload_to='Temples', blank=False)
    temple_pictures2 = models.ImageField(upload_to='Temples', blank=True)
    temple_pictures3 = models.ImageField(upload_to='Temples', blank=True)
    temple_pictures4 = models.ImageField(upload_to='Temples', blank=True)
    
    class Meta:
        verbose_name = 'Temples'
        verbose_name_plural = 'Temples'
    
    def __str__(self):
        return self.temple_name

    def __str__(self):
        return self.location

