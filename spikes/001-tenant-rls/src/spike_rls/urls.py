
from django.urls import include, path

from runtime.api import healthz

urlpatterns = [
    path("healthz", healthz, name="healthz"),
    path("api/", include("runtime.urls")),
]
