from django.db import models

# Create your models here.

class ShoppingMalls(models.Model):
    mall_name = models.CharField(max_length=100, blank=False)
    location = models.CharField(max_length=250, blank=False)
    description = models.TextField(max_length=1000, blank=False)
    opening_time = models.CharField(max_length=10, blank=True)
    closing_time = models.CharField(max_length=10, blank=True)
    contact = models.CharField(max_length=12, blank=True)
    mall_pictures1 = models.ImageField(upload_to='ShoppingMalls', blank=False)
    mall_pictures2 = models.ImageField(upload_to='ShoppingMalls', blank=True)
    mall_pictures3 = models.ImageField(upload_to='ShoppingMalls', blank=True)
    mall_pictures4 = models.ImageField(upload_to='ShoppingMalls', blank=True)
    
    class Meta:
        verbose_name = 'Shopping Malls'
        verbose_name_plural = 'Shopping Malls'
    
    def __str__(self):
        return self.mall_name

    def __str__(self):
        return self.location


