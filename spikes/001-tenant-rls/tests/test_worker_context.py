
from __future__ import annotations

from copy import deepcopy

import psycopg
import pytest
from django.conf import settings

from tests.support import SeedIds
from runtime.worker import count_records_from_envelope
from tenancy.context import TenantContext
from tenancy.envelope import sign_worker_envelope, verify_worker_envelope
from tenancy.exceptions import InvalidWorkerEnvelope


def _context(ids: SeedIds) -> TenantContext:
    return TenantContext(
        tenant_id=ids.tenant_a,
        principal_id=ids.principal_a,
        membership_id=ids.membership_a,
        application_id=ids.application_a,
        actor_type="user",
        request_id="worker-test",
    )


def test_worker_reconstructs_context_without_http_middleware(ids: SeedIds):
    envelope = sign_worker_envelope(
        _context(ids), secret=settings.WORKER_ENVELOPE_SECRET, ttl_seconds=60
    )
    assert count_records_from_envelope(envelope) == 1


def test_missing_signature_is_rejected(ids: SeedIds):
    envelope = sign_worker_envelope(
        _context(ids), secret=settings.WORKER_ENVELOPE_SECRET, ttl_seconds=60
    )
    envelope.pop("signature")
    with pytest.raises(InvalidWorkerEnvelope, match="missing"):
        count_records_from_envelope(envelope)


def test_tampered_envelope_is_rejected(ids: SeedIds):
    envelope = sign_worker_envelope(
        _context(ids), secret=settings.WORKER_ENVELOPE_SECRET, ttl_seconds=60
    )
    tampered = deepcopy(envelope)
    tampered["tenant_id"] = str(ids.tenant_b)
    with pytest.raises(InvalidWorkerEnvelope, match="signature"):
        count_records_from_envelope(tampered)


def test_expired_envelope_is_rejected(ids: SeedIds):
    envelope = sign_worker_envelope(
        _context(ids), secret=settings.WORKER_ENVELOPE_SECRET, ttl_seconds=10, now=100
    )
    with pytest.raises(InvalidWorkerEnvelope, match="expired"):
        verify_worker_envelope(
            envelope,
            secret=settings.WORKER_ENVELOPE_SECRET,
            max_ttl_seconds=300,
            now=111,
        )


def test_revoked_membership_is_rejected(admin_url: str, ids: SeedIds):
    envelope = sign_worker_envelope(
        _context(ids), secret=settings.WORKER_ENVELOPE_SECRET, ttl_seconds=60
    )
    with psycopg.connect(admin_url, autocommit=True) as connection:
        connection.execute(
            "UPDATE identity_membership SET is_active = false WHERE id = %s",
            (ids.membership_a,),
        )
    with pytest.raises(InvalidWorkerEnvelope, match="membership"):
        count_records_from_envelope(envelope)
