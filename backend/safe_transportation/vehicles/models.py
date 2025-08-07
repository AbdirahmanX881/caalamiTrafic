from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Vehicle(models.Model):
    driver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='vehicles')
    plate_number = models.CharField(max_length=20, unique=True)
    model = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.plate_number} ({self.driver.username})"
