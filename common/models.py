from django.db import models

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    delated_at = models.DateTimeField(null=True, blank=True)
    
    def delete(self):
        from django.utils import timezone
        self.delated_at = timezone.now
        
        self.save()
        return self
    
    
    def get_queryset(self):
        return self.objects.filter(delated_at__isnull= True)