from django.shortcuts import render

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import render
from .models import Car, TelemetryEvent, UpdateStatus
from .serializers import TelemetrySerializer, UpdateStatusSerializer
from .tasks import process_telemetry


class TelemetryView(APIView):

    def post(self, request):
        serializer = TelemetrySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data

        car, _ = Car.objects.get_or_create(
            vin=data["vin"],
            defaults={"firmware_version": data["firmware_version"]}
        )

        if TelemetryEvent.objects.filter(idempotency_key=data["idempotency_key"]).exists():
            return Response({"message": "Duplicate ignored"}, status=200)

        TelemetryEvent.objects.create(
            car=car,
            payload=data["payload"],
            idempotency_key=data["idempotency_key"]
        )

        process_telemetry.delay(car.id)

        return Response({"message": "Telemetry accepted"}, status=status.HTTP_202_ACCEPTED)


class UpdateView(APIView):

    def get(self, request, vin):
        try:
            car = Car.objects.get(vin=vin)
            update = UpdateStatus.objects.get(car=car)
            serializer = UpdateStatusSerializer(update)
            return Response(serializer.data)
        except:
            return Response({"update_type": "none"})

def dashboard(request):
    cars = Car.objects.all()
    return render(request, "dashboard/index.html", {"cars": cars})
