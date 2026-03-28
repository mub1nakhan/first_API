from django.contrib import admin
from main.models import (
    HomeComforts,
    HomeLocation,
    HomeNear,
    AdImages,
    Ad
)

@admin.register(HomeComforts)
class HomeComfortsAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "is_global", "author"]
    list_editable = ["title", "is_global", "author"] 


@admin.register(HomeNear)
class HomeNearAdmin(admin.ModelAdmin):
    list_display = ["id", "title", "is_global", "author"]
    list_editable = ["title", "is_global", "author"]


@admin.register(HomeLocation)
class HomeLocationAdmin(admin.ModelAdmin):
    list_display = ["id", "address", "long", "latt"]
    list_editable = ["address", "long", "latt"] 

admin.site.register(AdImages)

admin.site.register(Ad)
