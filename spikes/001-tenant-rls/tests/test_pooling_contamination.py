
from __future__ import annotations

from psycopg_pool import ConnectionPool

from tests.support import SeedIds


def _count_for_tenant(connection, tenant_id) -> int:
    with connection.transaction():
        connection.execute("SELECT set_config('app.tenant_id', %s, true)", (str(tenant_id),))
        return connection.execute("SELECT count(*) FROM runtime_record").fetchone()[0]


def _current_setting(connection):
    return connection.execute(
        "SELECT NULLIF(current_setting('app.tenant_id', true), '')"
    ).fetchone()[0]


def test_a_b_a_reuses_connection_without_context_residue(runtime_url: str, ids: SeedIds):
    pool = ConnectionPool(
        runtime_url,
        min_size=1,
        max_size=1,
        kwargs={"autocommit": True},
        open=True,
    )
    try:
        with pool.connection() as connection:
            backend_pid = connection.execute("SELECT pg_backend_pid()").fetchone()[0]
            assert _count_for_tenant(connection, ids.tenant_a) == 1

        with pool.connection() as connection:
            assert connection.execute("SELECT pg_backend_pid()").fetchone()[0] == backend_pid
            assert _current_setting(connection) is None
            assert connection.execute("SELECT count(*) FROM runtime_record").fetchone()[0] == 0
            assert _count_for_tenant(connection, ids.tenant_b) == 1

        with pool.connection() as connection:
            assert connection.execute("SELECT pg_backend_pid()").fetchone()[0] == backend_pid
            assert _current_setting(connection) is None
            assert _count_for_tenant(connection, ids.tenant_a) == 1
    finally:
        pool.close()


def test_rollback_also_clears_transaction_local_tenant(runtime_url: str, ids: SeedIds):
    pool = ConnectionPool(
        runtime_url,
        min_size=1,
        max_size=1,
        kwargs={"autocommit": True},
        open=True,
    )
    try:
        try:
            with pool.connection() as connection:
                with connection.transaction():
                    connection.execute(
                        "SELECT set_config('app.tenant_id', %s, true)",
                        (str(ids.tenant_a),),
                    )
                    assert connection.execute(
                        "SELECT count(*) FROM runtime_record"
                    ).fetchone()[0] == 1
                    raise RuntimeError("force rollback")
        except RuntimeError:
            pass

        with pool.connection() as connection:
            assert _current_setting(connection) is None
            assert connection.execute("SELECT count(*) FROM runtime_record").fetchone()[0] == 0
    finally:
        pool.close()
