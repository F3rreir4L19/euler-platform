
from __future__ import annotations

import psycopg
import pytest

from tests.support import SeedIds


def _bind_tenant(connection, tenant_id) -> None:
    connection.execute("SELECT set_config('app.tenant_id', %s, true)", (str(tenant_id),))


def test_runtime_role_without_context_reads_zero_rows(runtime_url: str):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        count = connection.execute("SELECT count(*) FROM runtime_record").fetchone()[0]
    assert count == 0


def test_direct_sql_is_filtered_by_rls(runtime_url: str, ids: SeedIds):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        with connection.transaction():
            _bind_tenant(connection, ids.tenant_a)
            rows = connection.execute("SELECT id FROM runtime_record ORDER BY id").fetchall()
    assert [row[0] for row in rows] == [ids.record_a]


def test_cross_tenant_update_matches_no_rows(runtime_url: str, ids: SeedIds):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        with connection.transaction():
            _bind_tenant(connection, ids.tenant_a)
            cursor = connection.execute(
                "UPDATE runtime_record SET data = '{\"name\":\"stolen\"}'::jsonb WHERE id = %s",
                (ids.record_b,),
            )
            assert cursor.rowcount == 0


def test_insert_with_foreign_tenant_fails_with_check(runtime_url: str, ids: SeedIds):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            with connection.transaction():
                _bind_tenant(connection, ids.tenant_a)
                connection.execute(
                    "INSERT INTO runtime_record "
                    "(id, tenant_id, application_id, data, version, created_at, updated_at) "
                    "VALUES (%s, %s, %s, '{}'::jsonb, 1, now(), now())",
                    (
                        'cc000000-0000-0000-0000-000000000003',
                        ids.tenant_b,
                        ids.application_b,
                    ),
                )


def test_update_cannot_move_row_to_another_tenant(runtime_url: str, ids: SeedIds):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            with connection.transaction():
                _bind_tenant(connection, ids.tenant_a)
                connection.execute(
                    "UPDATE runtime_record SET tenant_id = %s, application_id = %s WHERE id = %s",
                    (ids.tenant_b, ids.application_b, ids.record_a),
                )


def test_insert_without_context_fails_closed(runtime_url: str, ids: SeedIds):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            connection.execute(
                "INSERT INTO runtime_record "
                "(id, tenant_id, application_id, data, version, created_at, updated_at) "
                "VALUES (%s, %s, %s, '{}'::jsonb, 1, now(), now())",
                (
                    "dd000000-0000-0000-0000-000000000004",
                    ids.tenant_a,
                    ids.application_a,
                ),
            )


def test_composite_fk_rejects_cross_tenant_application_even_for_admin(
    admin_url: str, ids: SeedIds
):
    with psycopg.connect(admin_url, autocommit=True) as connection:
        with pytest.raises(psycopg.errors.ForeignKeyViolation):
            connection.execute(
                "INSERT INTO runtime_record "
                "(id, tenant_id, application_id, data, version, created_at, updated_at) "
                "VALUES (%s, %s, %s, '{}'::jsonb, 1, now(), now())",
                (
                    "ee000000-0000-0000-0000-000000000005",
                    ids.tenant_a,
                    ids.application_b,
                ),
            )


def test_runtime_role_cannot_read_identity_tables_directly(runtime_url: str):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            connection.execute("SELECT * FROM identity_membership").fetchall()


def test_membership_resolver_exposes_only_exact_active_match(runtime_url: str, ids: SeedIds):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        exact = connection.execute(
            "SELECT * FROM phase0_resolve_membership(%s, %s)",
            (ids.principal_a, "tenant-a"),
        ).fetchone()
        denied = connection.execute(
            "SELECT * FROM phase0_resolve_membership(%s, %s)",
            (ids.principal_a, "tenant-b"),
        ).fetchone()
    assert exact == (ids.tenant_a, ids.membership_a)
    assert denied is None
