
from __future__ import annotations

import uuid

from django.db import models

from control_plane.models import Application, Tenant


class RuntimeRecord(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    tenant = models.ForeignKey(Tenant, on_delete=models.PROTECT, related_name="runtime_records")
    application = models.ForeignKey(
        Application, on_delete=models.PROTECT, related_name="runtime_records"
    )
    data = models.JSONField(default=dict)
    version = models.PositiveBigIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "runtime_record"
        indexes = [
            models.Index(fields=("tenant", "application", "id"), name="record_tenant_app_idx")
        ]
