
from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True, slots=True)
class TenantContext:
    tenant_id: UUID
    principal_id: UUID
    membership_id: UUID
    actor_type: str
    request_id: str
    application_id: UUID | None = None
    trace_id: str | None = None

    def __post_init__(self) -> None:
        if self.actor_type not in {"user", "service", "support"}:
            raise ValueError("actor_type must be user, service, or support")
        if not self.request_id.strip():
            raise ValueError("request_id is required")
