# reports/serializers.py
from rest_framework import serializers
from .models import Report
from django.contrib.gis.geos import Point

class ReportSerializer(serializers.ModelSerializer):
    lat = serializers.FloatField(write_only=True, required=True)
    lng = serializers.FloatField(write_only=True, required=True)

    class Meta:
        model = Report
        fields = ['id', 'user', 'report_type', 'description', 'verified', 'resolved', 'created_at', 'lat', 'lng']
        read_only_fields = ['id', 'user', 'verified', 'resolved', 'created_at']

    def create(self, validated_data):
        lat = validated_data.pop('lat')
        lng = validated_data.pop('lng')
        validated_data['location'] = Point(lng, lat, srid=4326)
        validated_data['user'] = self.context['request'].user  # 🔥 Important: set the user from the request
        return super().create(validated_data)
