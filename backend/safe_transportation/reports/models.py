from django.contrib.gis.db import models
from django.conf import settings

class Report(models.Model):
    REPORT_TYPES = [
        ('traffic_jam', 'Traffic Jam'),
        ('accident', 'Accident'),
        ('dangerous_route', 'Dangerous Route'),
        ('blocked_road', 'Blocked Road'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPES)
    description = models.TextField(blank=True)
    location = models.PointField()  # GeoDjango spatial field for coordinates
    verified = models.BooleanField(default=False)
    resolved = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.report_type} by {self.user.username} at {self.location}"
