
from __future__ import annotations

import json
from uuid import UUID

from django.http import HttpRequest, JsonResponse
from django.views.decorators.http import require_http_methods

from control_plane.models import Application
from tenancy.context import TenantContext
from tenancy.database import tenant_transaction

from .models import RuntimeRecord


def healthz(_request: HttpRequest) -> JsonResponse:
    return JsonResponse({"status": "ok", "spike": "SPK-001"})


def _context(request: HttpRequest) -> TenantContext:
    context = getattr(request, "tenant_context", None)
    if not isinstance(context, TenantContext):
        raise RuntimeError("TenantContextMiddleware did not provide a verified context")
    return context


def _json_body(request: HttpRequest) -> dict:
    try:
        value = json.loads(request.body or b"{}")
    except json.JSONDecodeError as exc:
        raise ValueError("invalid_json") from exc
    if not isinstance(value, dict):
        raise ValueError("json_object_required")
    return value


def _record_payload(record: RuntimeRecord) -> dict:
    return {
        "id": str(record.id),
        "tenant_id": str(record.tenant_id),
        "application_id": str(record.application_id),
        "data": record.data,
        "version": record.version,
    }


@require_http_methods(["GET", "POST"])
def records_collection(request: HttpRequest) -> JsonResponse:
    context = _context(request)
    with tenant_transaction(context):
        if request.method == "GET":
            records = RuntimeRecord.objects.order_by("id")[:100]
            return JsonResponse({"results": [_record_payload(record) for record in records]})

        try:
            body = _json_body(request)
            application_id = UUID(str(body["application_id"]))
        except (KeyError, TypeError, ValueError):
            return JsonResponse({"error": "invalid_payload"}, status=400)

        data = body.get("data", {})
        if not isinstance(data, dict):
            return JsonResponse({"error": "data_must_be_object"}, status=400)

        application = Application.objects.filter(
            id=application_id,
            tenant_id=context.tenant_id,
            is_active=True,
        ).first()
        if application is None:
            return JsonResponse({"error": "application_not_found"}, status=404)

        record = RuntimeRecord.objects.create(
            tenant_id=context.tenant_id,
            application=application,
            data=data,
        )
        return JsonResponse(_record_payload(record), status=201)


@require_http_methods(["GET", "PATCH", "DELETE"])
def record_detail(request: HttpRequest, record_id: UUID) -> JsonResponse:
    context = _context(request)
    with tenant_transaction(context):
        record = RuntimeRecord.objects.filter(id=record_id).first()
        if record is None:
            return JsonResponse({"error": "record_not_found"}, status=404)

        if request.method == "GET":
            return JsonResponse(_record_payload(record))

        if request.method == "DELETE":
            record.delete()
            return JsonResponse({}, status=204)

        try:
            body = _json_body(request)
        except ValueError as exc:
            return JsonResponse({"error": str(exc)}, status=400)
        data = body.get("data")
        if not isinstance(data, dict):
            return JsonResponse({"error": "data_must_be_object"}, status=400)

        expected_version = body.get("version")
        if expected_version != record.version:
            return JsonResponse({"error": "version_conflict"}, status=409)

        record.data = data
        record.version += 1
        record.save(update_fields=["data", "version", "updated_at"])
        return JsonResponse(_record_payload(record))
