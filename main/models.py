from django.db import models
from common.models import BaseModel
from django.contrib.auth.models import User

class AdTypes(models.TextChoices):
    RENT = "rent", "Ijaraga olish"
    SELL = "sell", "Sotish"
    MATE = "mate", "Xonadosh"
    
    
    
class HomeTypes(models.TextChoices):
    YARD = "yard", "Hovli"
    APARTMENT = "apartment", "Kvartira"
    OFFICE = "office", "Offis"
    
    
class AdImages(BaseModel):
    image = models.ImageField(upload_to="ad-images/")
    
    
class HomeComforts(BaseModel):
    title = models.CharField(max_length=255)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    is_global = models.BooleanField(default=False)
    
      
    def __str__(self):
        return self.title
    
   
class HomeNear(BaseModel):
    title = models.CharField(max_length=255)
    author = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    is_global = models.BooleanField(default=False)
    
    
    def __str__(self):
        return self.title   
    
      
class HomeLocation(BaseModel):
    address = models.CharField(max_length=255)
    long = models.FloatField(null=True, blank=True)
    latt = models.FloatField(null=True, blank=True)
    
    def __str__(self):
        return self.address
    
    

class Ad(BaseModel):
    ad_type = models.CharField(max_length=10, choices=AdTypes.choices)
    home_type = models.CharField(max_length=15, choices=HomeTypes.choices, default=HomeTypes.APARTMENT)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    about = models.TextField(null=True, blank=True)
    rooms = models.PositiveSmallIntegerField(default=1)
    floor = models.IntegerField(default=0)
    all_floors = models.IntegerField(default=1)
    images = models.ManyToManyField(AdImages)
    comforts = models.ManyToManyField(HomeComforts)
    area = models.PositiveBigIntegerField()
    nears = models.ManyToManyField(HomeNear)
    location = models.ForeignKey(HomeLocation, on_delete=models.CASCADE)
    price = models.PositiveBigIntegerField()
    
    def __str__(self):
        return self.title 
    
    
    