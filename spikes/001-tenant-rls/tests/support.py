
from __future__ import annotations

from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class SeedIds:
    tenant_a: UUID = UUID("aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa")
    tenant_b: UUID = UUID("bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb")
    membership_a: UUID = UUID("a1000000-0000-0000-0000-000000000001")
    membership_b: UUID = UUID("b2000000-0000-0000-0000-000000000002")
    principal_a: UUID = UUID("10000000-0000-0000-0000-000000000001")
    principal_b: UUID = UUID("20000000-0000-0000-0000-000000000002")
    principal_outsider: UUID = UUID("30000000-0000-0000-0000-000000000003")
    application_a: UUID = UUID("aa000000-0000-0000-0000-000000000001")
    application_b: UUID = UUID("bb000000-0000-0000-0000-000000000002")
    record_a: UUID = UUID("aaa00000-0000-0000-0000-000000000001")
    record_b: UUID = UUID("bbb00000-0000-0000-0000-000000000002")


def auth_headers(token: str, tenant_slug: str, **extra: str) -> dict[str, str]:
    headers = {
        "HTTP_AUTHORIZATION": f"Bearer {token}",
        "HTTP_X_TENANT_SLUG": tenant_slug,
        "HTTP_X_REQUEST_ID": f"test-{token}-{tenant_slug}",
    }
    headers.update(extra)
    return headers
