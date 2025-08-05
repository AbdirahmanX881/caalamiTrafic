from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from reports.views import ReportViewSet

router = routers.DefaultRouter()
router.register('reports', ReportViewSet, basename='report')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include(router.urls)),
]
