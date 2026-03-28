from django.shortcuts import render, redirect
from django.http import JsonResponse, HttpResponse
from django.views.decorators.csrf import csrf_exempt
from main.models import Ad, HomeComforts, HomeNear
from django.contrib.auth.models import User


def test_api(request):
    return JsonResponse(
        {
            
            "success": True,
            "messages": "fist api is working"
            
        }
        
    )
@csrf_exempt
def salomlashish(request: HttpResponse):
    name = request.GET.get("name", None)
    
    
    if name:
        text = "Salom " + str(name)
    else:
        text = "Salom"
        
    return JsonResponse({
        
        "success": True,
        "messages": text
    })
@csrf_exempt
def create_comforts_api(request):
    user = User.objects.get(id=1)
    title = request.POST.get("title", None)
    is_global = request.POST.get("is_global", False)
    
    if not title:
        return JsonResponse({
            
            "success": True,
            "messages": "title majburiy"
            
        })
        
    if HomeComforts.objects.filter(title=title).exists():
        return JsonResponse({
            "success": True,
            "messages": "allaqachon mavjud"
        })
    
    HomeComforts.objects.create(
        title=title,
        author = user,
        is_global = is_global
    )
    
    return JsonResponse({
        "success": True,
        "messages": "yaratildi"
        
    })

def list_comforts_api(request):
    comforts = HomeComforts.objects.all()
    data = {}
    for c in comforts:
        data[c.id] = {
            
            "title":c.title,
            "is_global": c.is_global
            
        }
    return JsonResponse(data)

@csrf_exempt
def add_source_api(request):
    user = User.objects.get(id=1)
    title = request.POST.get("title", None)
    is_global = True if request.POST.get("is_global", "False").lower() == "true" else False
    
    
    
    if not user:
        return JsonResponse({
            
            "success": True,
            "messages": "yaqindagi manbalarni kiriting"
            
            })
        
    HomeNear.objects.create(
        title = title,
        author = user,
        is_global = is_global
    )
    
    return JsonResponse({
        
        "success": True,
        "message": "yaratildi"
        
        
    })