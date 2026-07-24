
from __future__ import annotations

import hashlib
import hmac
import json
import time
from typing import Any, Mapping
from uuid import UUID, uuid4

from .context import TenantContext
from .exceptions import InvalidWorkerEnvelope
from .resolver import validate_active_membership

_REQUIRED = {
    "tenant_id",
    "principal_id",
    "membership_id",
    "actor_type",
    "request_id",
    "issued_at",
    "expires_at",
    "nonce",
    "signature",
}


def _canonical(payload: Mapping[str, Any]) -> bytes:
    return json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")


def sign_worker_envelope(
    context: TenantContext,
    *,
    secret: str,
    ttl_seconds: int = 60,
    now: int | None = None,
) -> dict[str, Any]:
    issued_at = int(time.time() if now is None else now)
    payload: dict[str, Any] = {
        "tenant_id": str(context.tenant_id),
        "principal_id": str(context.principal_id),
        "membership_id": str(context.membership_id),
        "application_id": str(context.application_id) if context.application_id else None,
        "actor_type": context.actor_type,
        "request_id": context.request_id,
        "trace_id": context.trace_id,
        "issued_at": issued_at,
        "expires_at": issued_at + ttl_seconds,
        "nonce": str(uuid4()),
    }
    payload["signature"] = hmac.new(
        secret.encode("utf-8"), _canonical(payload), hashlib.sha256
    ).hexdigest()
    return payload


def verify_worker_envelope(
    envelope: Mapping[str, Any],
    *,
    secret: str,
    max_ttl_seconds: int,
    now: int | None = None,
) -> TenantContext:
    missing = _REQUIRED.difference(envelope)
    if missing:
        raise InvalidWorkerEnvelope(f"missing envelope fields: {sorted(missing)}")

    payload = dict(envelope)
    supplied_signature = str(payload.pop("signature"))
    expected_signature = hmac.new(
        secret.encode("utf-8"), _canonical(payload), hashlib.sha256
    ).hexdigest()
    if not hmac.compare_digest(supplied_signature, expected_signature):
        raise InvalidWorkerEnvelope("invalid envelope signature")

    current_time = int(time.time() if now is None else now)
    issued_at = int(payload["issued_at"])
    expires_at = int(payload["expires_at"])
    if expires_at <= current_time:
        raise InvalidWorkerEnvelope("expired envelope")
    if issued_at > current_time + 30:
        raise InvalidWorkerEnvelope("envelope issued in the future")
    if expires_at - issued_at > max_ttl_seconds:
        raise InvalidWorkerEnvelope("envelope TTL exceeds the configured maximum")

    try:
        context = TenantContext(
            tenant_id=UUID(str(payload["tenant_id"])),
            principal_id=UUID(str(payload["principal_id"])),
            membership_id=UUID(str(payload["membership_id"])),
            application_id=(
                UUID(str(payload["application_id"])) if payload.get("application_id") else None
            ),
            actor_type=str(payload["actor_type"]),
            request_id=str(payload["request_id"]),
            trace_id=str(payload["trace_id"]) if payload.get("trace_id") else None,
        )
    except (TypeError, ValueError) as exc:
        raise InvalidWorkerEnvelope("invalid envelope field type") from exc

    if not validate_active_membership(
        context.principal_id, context.tenant_id, context.membership_id
    ):
        raise InvalidWorkerEnvelope("membership is inactive, revoked, or mismatched")
    return context
