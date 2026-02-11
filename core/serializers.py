from rest_framework import serializers
from .models import Car, TelemetryEvent, UpdateStatus

class TelemetrySerializer(serializers.Serializer):
    vin = serializers.CharField()
    firmware_version = serializers.CharField()
    payload = serializers.JSONField()
    idempotency_key = serializers.CharField()


class UpdateStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = UpdateStatus
        fields = ["update_type", "version", "last_checked"]
