
from __future__ import annotations

import os

import django
import psycopg
import pytest
from django.db import close_old_connections
from django.test import Client

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "spike_rls.settings_runtime")
django.setup()


from tests.support import SeedIds


@pytest.fixture(scope="session")
def ids() -> SeedIds:
    return SeedIds()


@pytest.fixture(scope="session")
def runtime_url() -> str:
    return os.environ.get(
        "PHASE0_RUNTIME_DATABASE_URL",
        "postgresql://phase0_runtime:runtime_dev_only@localhost:55432/phase0",
    )


@pytest.fixture(scope="session")
def admin_url() -> str:
    return os.environ.get(
        "PHASE0_ADMIN_DATABASE_URL",
        "postgresql://postgres:postgres_dev_only@localhost:55432/phase0",
    )


@pytest.fixture(autouse=True)
def seeded_database(admin_url: str, ids: SeedIds):
    close_old_connections()
    with psycopg.connect(admin_url, autocommit=True) as connection:
        connection.execute(
            "TRUNCATE TABLE runtime_record, catalog_application, "
            "identity_membership, identity_tenant CASCADE"
        )
        connection.execute(
            "INSERT INTO identity_tenant (id, slug, name, is_active) VALUES "
            "(%s, 'tenant-a', 'Tenant A', true), (%s, 'tenant-b', 'Tenant B', true)",
            (ids.tenant_a, ids.tenant_b),
        )
        connection.execute(
            "INSERT INTO identity_membership "
            "(id, tenant_id, principal_id, is_active) VALUES "
            "(%s, %s, %s, true), (%s, %s, %s, true)",
            (
                ids.membership_a,
                ids.tenant_a,
                ids.principal_a,
                ids.membership_b,
                ids.tenant_b,
                ids.principal_b,
            ),
        )
        connection.execute(
            "INSERT INTO catalog_application (id, tenant_id, key, name, is_active) VALUES "
            "(%s, %s, 'requests', 'Requests A', true), "
            "(%s, %s, 'requests', 'Requests B', true)",
            (ids.application_a, ids.tenant_a, ids.application_b, ids.tenant_b),
        )
        connection.execute(
            "INSERT INTO runtime_record "
            "(id, tenant_id, application_id, data, version, created_at, updated_at) VALUES "
            "(%s, %s, %s, '{\"name\": \"A\"}'::jsonb, 1, now(), now()), "
            "(%s, %s, %s, '{\"name\": \"B\"}'::jsonb, 1, now(), now())",
            (
                ids.record_a,
                ids.tenant_a,
                ids.application_a,
                ids.record_b,
                ids.tenant_b,
                ids.application_b,
            ),
        )
    yield
    close_old_connections()


@pytest.fixture
def client() -> Client:
    return Client()

