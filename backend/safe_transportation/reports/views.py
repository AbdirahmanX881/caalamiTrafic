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
        else:
            permission_classes = [IsAdmin]
        return [permission() for permission in permission_classes]

    @action(detail=False, methods=['post'], permission_classes=[IsDriver])
    def report_issue(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'], permission_classes=[IsDriver])
    def nearby_reports(self, request):
        try:
            lat = float(request.query_params.get('lat'))
            lng = float(request.query_params.get('lng'))
        except (TypeError, ValueError):
            return Response({'error': 'Invalid or missing lat/lng parameters'}, status=status.HTTP_400_BAD_REQUEST)

        user_location = Point(lng, lat, srid=4326)
        nearby_reports = Report.objects.annotate(distance=Distance('location', user_location)).order_by('distance')[:10]
        serializer = self.get_serializer(nearby_reports, many=True)
        return Response(serializer.data)

    @action(detail=True, methods=['post'], permission_classes=[IsAuthority])
    def verify(self, request, pk=None):
        report = self.get_object()
        report.verified = True
        report.save()
        return Response({'status': 'report verified'})

    @action(detail=True, methods=['post'], permission_classes=[IsAuthority])
    def resolve(self, request, pk=None):
        report = self.get_object()
        report.resolved = True
        report.save()
        return Response({'status': 'report resolved'})

    @action(detail=True, methods=['post'], permission_classes=[IsAdmin])
    def send_alert(self, request, pk=None):
        report = self.get_object()
        # TODO: Implement push notification sending here (e.g., Firebase Cloud Messaging)
        return Response({'status': 'alert sent'})
