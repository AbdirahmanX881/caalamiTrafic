# safe_transportation/urls.py
from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from reports.views import ReportViewSet
from django.http import JsonResponse

# JWT
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

# User views
from users.auth_views import RegisterView

def home(request):
    return JsonResponse({'message': 'Welcome to the Safe Transportation API'})

router = routers.DefaultRouter()
router.register(r'reports', ReportViewSet, basename='report')

urlpatterns = [
    path('', home),
    path('admin/', admin.site.urls),

    # Auth
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/register/', RegisterView.as_view(), name='register'),

    # Reports
    path('api/', include(router.urls)),

    # Users
    path('api/users/', include('users.urls')),

    # Vehicles
    path('api/vehicles/', include('vehicles.urls')),

    # Locations
    path('api/locations/', include('locations.urls')),
]
