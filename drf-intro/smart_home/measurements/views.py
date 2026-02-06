# views.py

from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated
from .models import Sensor, Measurement
from .serializers import SensorSerializer, MeasurementSerializer, SensorDetailSerializer


class SensorViewSet(ModelViewSet):
    """ViewSet для управления датчиками."""
    queryset = Sensor.objects.all()

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return SensorDetailSerializer
        return SensorSerializer



class MeasurementViewSet(ModelViewSet):
    """ViewSet для добавления измерений."""
    queryset = Measurement.objects.all()
    serializer_class = MeasurementSerializer

    def perform_create(self, serializer):
        serializer.save(sensor_id=self.request.data['sensor_id'])
