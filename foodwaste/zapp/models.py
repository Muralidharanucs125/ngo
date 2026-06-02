from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class FoodPost(models.Model):
    STATUS = [
        ('POSTED', 'Posted'),
        ('CLAIMED', 'Claimed'),
        ('PICKED', 'Picked'),
    ]

    hotel = models.ForeignKey(User, on_delete=models.CASCADE)
    food_name = models.CharField(max_length=200)
    quantity = models.CharField(max_length=100)
    description = models.TextField()
    lat = models.FloatField()
    lng = models.FloatField()
    available_until = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS, default='POSTED')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.food_name