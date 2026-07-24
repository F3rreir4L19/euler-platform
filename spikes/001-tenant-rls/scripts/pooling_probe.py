
from __future__ import annotations

import os
from uuid import UUID

from psycopg_pool import ConnectionPool

A = UUID("aaaaaaaa-aaaa-aaaa-aaaa-aaaaaaaaaaaa")
B = UUID("bbbbbbbb-bbbb-bbbb-bbbb-bbbbbbbbbbbb")
url = os.environ["PHASE0_RUNTIME_DATABASE_URL"]


def probe(connection, label: str, tenant_id: UUID | None) -> None:
    before = connection.execute(
        "SELECT NULLIF(current_setting('app.tenant_id', true), '')"
    ).fetchone()[0]
    if tenant_id is None:
        count = connection.execute("SELECT count(*) FROM runtime_record").fetchone()[0]
    else:
        with connection.transaction():
            connection.execute(
                "SELECT set_config('app.tenant_id', %s, true)", (str(tenant_id),)
            )
            count = connection.execute("SELECT count(*) FROM runtime_record").fetchone()[0]
    after = connection.execute(
        "SELECT NULLIF(current_setting('app.tenant_id', true), '')"
    ).fetchone()[0]
    pid = connection.execute("SELECT pg_backend_pid()").fetchone()[0]
    print(f"{label}: pid={pid} before={before!r} count={count} after={after!r}")


pool = ConnectionPool(url, min_size=1, max_size=1, kwargs={"autocommit": True}, open=True)
try:
    with pool.connection() as connection:
        probe(connection, "A", A)
    with pool.connection() as connection:
        probe(connection, "clean-after-A", None)
        probe(connection, "B", B)
    with pool.connection() as connection:
        probe(connection, "clean-after-B", None)
        probe(connection, "A-again", A)
finally:
    pool.close()
