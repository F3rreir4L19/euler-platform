
from __future__ import annotations

import json

import psycopg

from tests.support import SeedIds, auth_headers


def test_tenant_a_lists_only_its_records(client, ids: SeedIds):
    response = client.get("/api/records", **auth_headers("token-a", "tenant-a"))
    assert response.status_code == 200
    assert [item["id"] for item in response.json()["results"]] == [str(ids.record_a)]


def test_cross_tenant_record_is_indistinguishable_from_missing(client, ids: SeedIds):
    response = client.get(
        f"/api/records/{ids.record_b}", **auth_headers("token-a", "tenant-a")
    )
    assert response.status_code == 404
    assert response.json() == {"error": "record_not_found"}


def test_cross_tenant_patch_is_blocked_before_write(client, ids: SeedIds):
    response = client.patch(
        f"/api/records/{ids.record_b}",
        data=json.dumps({"version": 1, "data": {"name": "stolen"}}),
        content_type="application/json",
        **auth_headers("token-a", "tenant-a"),
    )
    assert response.status_code == 404


def test_missing_tenant_selection_fails_closed(client):
    response = client.get("/api/records", HTTP_AUTHORIZATION="Bearer token-a")
    assert response.status_code == 400
    assert response.json() == {"error": "tenant_selection_required"}


def test_tenant_slug_without_active_membership_is_denied(client):
    response = client.get("/api/records", **auth_headers("token-a", "tenant-b"))
    assert response.status_code == 403


def test_untrusted_tenant_id_header_is_ignored(client, ids: SeedIds):
    response = client.get(
        "/api/records",
        **auth_headers("token-a", "tenant-a", HTTP_X_TENANT_ID=str(ids.tenant_b)),
    )
    assert response.status_code == 200
    assert [item["tenant_id"] for item in response.json()["results"]] == [str(ids.tenant_a)]


def test_create_derives_tenant_from_context_not_body(client, admin_url: str, ids: SeedIds):
    response = client.post(
        "/api/records",
        data=json.dumps(
            {
                "tenant_id": str(ids.tenant_b),
                "application_id": str(ids.application_a),
                "data": {"name": "created-by-a"},
            }
        ),
        content_type="application/json",
        **auth_headers("token-a", "tenant-a"),
    )
    assert response.status_code == 201
    created_id = response.json()["id"]
    with psycopg.connect(admin_url) as connection:
        row = connection.execute(
            "SELECT tenant_id, data->>'name' FROM runtime_record WHERE id = %s", (created_id,)
        ).fetchone()
    assert str(row[0]) == str(ids.tenant_a)
    assert row[1] == "created-by-a"


def test_cross_tenant_application_cannot_be_used_for_insert(client, ids: SeedIds):
    response = client.post(
        "/api/records",
        data=json.dumps(
            {"application_id": str(ids.application_b), "data": {"name": "forbidden"}}
        ),
        content_type="application/json",
        **auth_headers("token-a", "tenant-a"),
    )
    assert response.status_code == 404
