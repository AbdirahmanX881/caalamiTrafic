# reports/views.py
from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Report
from .serializers import ReportSerializer
from users.permissions import IsDriver, IsAuthority, IsAdmin
from django.contrib.gis.geos import Point
from django.contrib.gis.db.models.functions import Distance
from rest_framework.permissions import IsAuthenticated

class ReportViewSet(viewsets.ModelViewSet):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    permission_classes = [IsAuthenticated]

    def get_permissions(self):
        if self.action in ['create', 'list', 'retrieve', 'report_issue', 'nearby_reports', 'my_reports']:
            permission_classes = [IsAuthenticated]
        elif self.action in ['verify', 'resolve']:
            permission_classes = [IsAuthority | IsAdmin]
        elif self.action in ['all_reports']:
            permission_classes = [IsAdmin]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    @action(detail=False, methods=['get'])
    def nearby_reports(self, request):
        lat = request.query_params.get('lat')
        lng = request.query_params.get('lng')

        if not lat or not lng:
            return Response({'error': 'Missing lat/lng parameters'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            lat = float(lat)
            lng = float(lng)
        except ValueError:
            return Response({'error': 'Invalid lat/lng format'}, status=status.HTTP_400_BAD_REQUEST)

        user_location = Point(lng, lat, srid=4326)
        nearby_reports = Report.objects.annotate(
            distance=Distance('location', user_location)
        ).order_by('distance')[:10]

        serializer = self.get_serializer(nearby_reports, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        report = self.get_object()
        report.resolved = True
        report.save()
        return Response({'status': 'report resolved'})

    @action(detail=False, methods=['get'])
    def my_reports(self, request):
        reports = Report.objects.filter(user=request.user)
        serializer = self.get_serializer(reports, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def all_reports(self, request):
        reports = Report.objects.all().order_by('-created_at')
        serializer = self.get_serializer(reports, many=True)
        return Response(serializer.data)
