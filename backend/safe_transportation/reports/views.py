from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import Report
from .serializers import ReportSerializer
from users.permissions import IsDriver, IsAuthority, IsAdmin
from django.contrib.gis.geos import Point
from django.contrib.gis.db.models.functions import Distance

class ReportViewSet(viewsets.ModelViewSet):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer

    def get_permissions(self):
        if self.action in ['create', 'list', 'retrieve', 'report_issue', 'nearby_reports']:
            permission_classes = [IsDriver]
        elif self.action in ['verify', 'resolve']:
            permission_classes = [IsAuthority]
        elif self.action in ['send_alert']:
            permission_classes = [IsAdmin]
        else:
            permission_classes = []
        return [permission() for permission in permission_classes]

    @action(detail=False, methods=['post'])
    def report_issue(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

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
    def verify(self, request, pk=None):
        report = self.get_object()
        report.verified = True
        report.save()
        return Response({'status': 'report verified'})

    @action(detail=True, methods=['post'])
    def resolve(self, request, pk=None):
        report = self.get_object()
        report.resolved = True
        report.save()
        return Response({'status': 'report resolved'})

    @action(detail=True, methods=['post'])
    def send_alert(self, request, pk=None):
        report = self.get_object()
        # 🔔 TODO: Add Firebase push notification or any alert system
        return Response({'status': 'alert sent'})
