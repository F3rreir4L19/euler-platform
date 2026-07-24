
from __future__ import annotations

from uuid import UUID

from django.db import connection

from .exceptions import TenantContextError


def resolve_active_membership(principal_id: UUID, tenant_slug: str) -> tuple[UUID, UUID]:
    """Resolve an explicit tenant selection through a SECURITY DEFINER function.

    The runtime role has no direct SELECT privilege on the identity tables.
    """

    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT tenant_id, membership_id FROM phase0_resolve_membership(%s, %s)",
            [str(principal_id), tenant_slug],
        )
        row = cursor.fetchone()
    if row is None:
        raise TenantContextError("active membership not found")
    return UUID(str(row[0])), UUID(str(row[1]))


def validate_active_membership(
    principal_id: UUID, tenant_id: UUID, membership_id: UUID
) -> bool:
    with connection.cursor() as cursor:
        cursor.execute(
            "SELECT phase0_validate_membership(%s, %s, %s)",
            [str(principal_id), str(tenant_id), str(membership_id)],
        )
        row = cursor.fetchone()
    return bool(row and row[0])
