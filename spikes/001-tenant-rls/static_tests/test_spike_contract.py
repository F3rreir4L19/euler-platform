
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_policy_source_contains_force_using_and_with_check():
    sql = (ROOT / "sql/rls.sql").read_text(encoding="utf-8")
    assert "FORCE ROW LEVEL SECURITY" in sql
    assert "USING (tenant_id = phase0_current_tenant_id())" in sql
    assert "WITH CHECK (tenant_id = phase0_current_tenant_id())" in sql
    assert "NOBYPASSRLS" not in sql  # role creation belongs to the init script


def test_runtime_role_is_created_without_privilege_escalation():
    script = (ROOT / "docker/postgres/init/001_init_roles_and_database.sh").read_text(
        encoding="utf-8"
    )
    assert "CREATE ROLE phase0_runtime" in script
    assert "NOBYPASSRLS" in script
    assert "NOSUPERUSER" in script
    assert "NOCREATEROLE" in script


def test_tenant_binding_is_transaction_local():
    source = (ROOT / "src/tenancy/database.py").read_text(encoding="utf-8")
    assert "set_config('app.tenant_id', %s, true)" in source
    assert "transaction.atomic" in source
    assert "SET app.tenant_id" not in source


def test_middleware_does_not_trust_tenant_id_header():
    source = (ROOT / "src/tenancy/middleware.py").read_text(encoding="utf-8")
    assert "X-Tenant-Slug" in source
    assert "X-Tenant-ID" not in source
    assert "resolve_active_membership" in source


def test_worker_does_not_import_http_middleware():
    source = (ROOT / "src/runtime/worker.py").read_text(encoding="utf-8")
    assert "tenancy.middleware" not in source
    assert "verify_worker_envelope" in source
    assert "tenant_transaction" in source
