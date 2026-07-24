
from __future__ import annotations

from typing import Any, Mapping

from django.conf import settings

from tenancy.database import tenant_transaction
from tenancy.envelope import verify_worker_envelope

from .models import RuntimeRecord


def count_records_from_envelope(envelope: Mapping[str, Any]) -> int:
    """Minimal worker entry point that does not depend on HTTP middleware."""

    context = verify_worker_envelope(
        envelope,
        secret=settings.WORKER_ENVELOPE_SECRET,
        max_ttl_seconds=settings.WORKER_ENVELOPE_MAX_TTL_SECONDS,
    )
    with tenant_transaction(context):
        return RuntimeRecord.objects.count()
