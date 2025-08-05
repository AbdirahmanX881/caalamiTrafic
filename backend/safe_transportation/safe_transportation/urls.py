from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from reports.views import ReportViewSet

# Import JWT views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

router = routers.DefaultRouter()
router.register(r'reports', ReportViewSet, basename='report')

urlpatterns = [
    path('admin/', admin.site.urls),

    # JWT auth endpoints:
    path('api/token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),  # Login - get tokens
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),  # Refresh access token

    path('api/', include(router.urls)),
]
