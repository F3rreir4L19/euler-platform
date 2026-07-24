
from __future__ import annotations

from contextlib import contextmanager
from typing import Iterator
from uuid import UUID

from django.db import connections, transaction

from .context import TenantContext
from .exceptions import TenantContextError


@contextmanager
def tenant_transaction(
    context: TenantContext, *, using: str = "default"
) -> Iterator[None]:
    """Open a transaction and bind the verified tenant with transaction-local scope."""

    if not isinstance(context.tenant_id, UUID):
        raise TenantContextError("tenant_id must be a UUID")

    with transaction.atomic(using=using):
        connection = connections[using]
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT set_config('app.tenant_id', %s, true)",
                [str(context.tenant_id)],
            )
            cursor.execute("SELECT current_setting('app.tenant_id', true)")
            configured = cursor.fetchone()[0]
        if configured != str(context.tenant_id):
            raise TenantContextError("PostgreSQL tenant context was not applied")

        if context.actor_type == "user":
            with connection.cursor() as cursor:
                cursor.execute(
                    "SELECT phase0_validate_membership(%s, %s, %s)",
                    [
                        str(context.principal_id),
                        str(context.tenant_id),
                        str(context.membership_id),
                    ],
                )
                membership_valid = bool(cursor.fetchone()[0])
            if not membership_valid:
                raise TenantContextError("membership was revoked or mismatched")
        yield


def current_tenant_setting(*, using: str = "default") -> str | None:
    with connections[using].cursor() as cursor:
        cursor.execute("SELECT current_setting('app.tenant_id', true)")
        value = cursor.fetchone()[0]
    return value or None
