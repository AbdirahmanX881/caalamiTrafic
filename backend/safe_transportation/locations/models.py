from django.db import models
from django.contrib.auth import get_user_model
from django.contrib.gis.db import models as geomodels

User = get_user_model()

class Location(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='locations')
    coordinates = geomodels.PointField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} @ {self.timestamp}"
