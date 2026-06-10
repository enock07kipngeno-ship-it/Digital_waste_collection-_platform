from django.db import models
from django.contrib.auth import get_user_model

# Create your models here.


User = get_user_model()

class WasteRequest(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    )
    
    WASTE_TYPE_CHOICES = (
        ('e_waste', 'E-Waste - Electronics'),
        ('plastic', 'Plastic'),
        ('metal', 'Metal'),
        ('battery', 'Batteries'),
        ('other', 'Other'),
    )
    
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='waste_requests')
    collector = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_requests')
    waste_type = models.CharField(max_length=20, choices=WASTE_TYPE_CHOICES)
    description = models.TextField(help_text="Describe the waste items")
    quantity = models.CharField(max_length=50, help_text="e.g., 2 laptops, 5kg")
    location = models.CharField(max_length=255, help_text="Pickup address")
    phone_number = models.CharField(max_length=15)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.username} - {self.waste_type} - {self.status}"