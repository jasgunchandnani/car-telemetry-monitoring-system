from django.db import models

from django.db import models

class Car(models.Model):
    vin = models.CharField(max_length=64, unique=True)
    firmware_version = models.CharField(max_length=32)
    last_seen = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.vin


class TelemetryEvent(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE)
    payload = models.JSONField()
    idempotency_key = models.CharField(max_length=64, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)


class UpdateStatus(models.Model):
    car = models.OneToOneField(Car, on_delete=models.CASCADE)
    update_type = models.CharField(max_length=32, default="none")
    version = models.CharField(max_length=32, null=True, blank=True)
    last_checked = models.DateTimeField(auto_now=True)
