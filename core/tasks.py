import time
import random
from celery import shared_task
from django.conf import settings
from django.core.cache import cache
from .models import Car, UpdateStatus

LAST_CALL_KEY = "last_monitoring_call"


def rate_limit():
    last_call = cache.get(LAST_CALL_KEY)
    now = time.time()

    if last_call:
        diff = now - last_call
        if diff < 1 / settings.ALLOWED_MONITORING_CALLS_PER_SECOND:
            time.sleep((1 / settings.ALLOWED_MONITORING_CALLS_PER_SECOND) - diff)

    cache.set(LAST_CALL_KEY, time.time())


def mock_monitoring_service(firmware_version):
    """
    Simulates expensive monitoring service
    """
    time.sleep(1)  # simulate latency

    if firmware_version != "v2.0":
        return {"update_type": "critical", "version": "v2.0"}

    return {"update_type": "none", "version": None}


@shared_task(bind=True, max_retries=3)
def process_telemetry(self, car_id):
    try:
        car = Car.objects.get(id=car_id)

        cache_key = f"firmware_update_{car.firmware_version}"
        cached = cache.get(cache_key)

        if cached:
            result = cached
        else:
            rate_limit()
            result = mock_monitoring_service(car.firmware_version)
            cache.set(cache_key, result, timeout=60)

        update_status, _ = UpdateStatus.objects.get_or_create(car=car)
        update_status.update_type = result["update_type"]
        update_status.version = result["version"]
        update_status.save()

    except Exception as e:
        raise self.retry(exc=e, countdown=5)
