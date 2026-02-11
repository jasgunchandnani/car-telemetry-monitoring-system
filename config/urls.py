from django.contrib import admin
from django.urls import path
from core.views import TelemetryView, UpdateView, dashboard

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/telemetry/', TelemetryView.as_view()),
    path('api/updates/<str:vin>/', UpdateView.as_view()),
    path('', dashboard),
]
