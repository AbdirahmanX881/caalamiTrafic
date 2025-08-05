from django.contrib import admin
from .models import Report  # Assuming your model name is Report

admin.site.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ('id', 'report_type', 'description', 'verified', 'resolved', 'created_at', 'user')
    list_filter = ('report_type', 'verified', 'resolved', 'created_at')
    search_fields = ('description', 'report_type')
