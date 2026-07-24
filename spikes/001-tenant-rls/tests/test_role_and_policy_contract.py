
from __future__ import annotations

import psycopg


def test_runtime_role_is_not_owner_or_bypassrls(runtime_url: str):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        role = connection.execute(
            "SELECT rolname, rolsuper, rolcreaterole, rolcreatedb, rolbypassrls "
            "FROM pg_roles WHERE rolname = current_user"
        ).fetchone()
        ownership = connection.execute(
            "SELECT count(*) FROM pg_class WHERE relowner = (SELECT oid FROM pg_roles WHERE rolname = current_user) "
            "AND relname IN ('catalog_application', 'runtime_record')"
        ).fetchone()[0]
    assert role == ("phase0_runtime", False, False, False, False)
    assert ownership == 0


def test_rls_is_enabled_and_forced(runtime_url: str):
    with psycopg.connect(runtime_url, autocommit=True) as connection:
        rows = connection.execute(
            "SELECT relname, relrowsecurity, relforcerowsecurity FROM pg_class "
            "WHERE relname IN ('catalog_application', 'runtime_record') ORDER BY relname"
        ).fetchall()
    assert rows == [
        ("catalog_application", True, True),
        ("runtime_record", True, True),
    ]
