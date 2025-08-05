from django.contrib import admin
from .models import CustomUser  # Assuming you are using a custom user model

admin.site.register(CustomUser)
