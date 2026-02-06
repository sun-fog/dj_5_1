# serializers.py

from rest_framework import serializers
from .models import Sensor, Measurement


class SensorSerializer(serializers.ModelSerializer):
    """Сериализатор для создания/изменения датчика."""
    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description']



class MeasurementSerializer(serializers.ModelSerializer):
    """Сериализатор для измерения температуры."""
    class Meta:
        model = Measurement
        fields = ['temperature', 'created_at']



class SensorDetailSerializer(serializers.ModelSerializer):
    """Сериализатор для детальной информации о датчике."""
    measurements = MeasurementSerializer(read_only=True, many=True)

    class Meta:
        model = Sensor
        fields = ['id', 'name', 'description', 'measurements']

