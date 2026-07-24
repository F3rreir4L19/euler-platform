
from django.urls import path

from .api import record_detail, records_collection

urlpatterns = [
    path("records", records_collection, name="records-collection"),
    path("records/<uuid:record_id>", record_detail, name="record-detail"),
]
