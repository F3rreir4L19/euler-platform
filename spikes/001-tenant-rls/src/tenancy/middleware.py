
from __future__ import annotations

from uuid import UUID, uuid4

from django.conf import settings
from django.http import JsonResponse

from .context import TenantContext
from .exceptions import TenantContextError
from .resolver import resolve_active_membership


class TenantContextMiddleware:
    """Resolve identity + explicit tenant selection into an immutable context.

    The bearer tokens are a deliberately tiny test authenticator. A tenant identifier
    from the request is never accepted by itself: it must resolve to an active
    membership for the authenticated principal.
    """

    public_paths = frozenset({"/healthz"})

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path in self.public_paths:
            return self.get_response(request)

        token = self._bearer_token(request)
        if token is None:
            return JsonResponse({"error": "authentication_required"}, status=401)

        principal_raw = settings.SPIKE_IDENTITY_TOKENS.get(token)
        if principal_raw is None:
            return JsonResponse({"error": "invalid_identity"}, status=401)

        tenant_slug = request.headers.get("X-Tenant-Slug", "").strip()
        if not tenant_slug:
            return JsonResponse({"error": "tenant_selection_required"}, status=400)

        try:
            principal_id = UUID(str(principal_raw))
            tenant_id, membership_id = resolve_active_membership(principal_id, tenant_slug)
        except (ValueError, TenantContextError):
            return JsonResponse({"error": "tenant_membership_denied"}, status=403)

        request_id = request.headers.get("X-Request-ID", "").strip() or str(uuid4())
        request.tenant_context = TenantContext(
            tenant_id=tenant_id,
            principal_id=principal_id,
            membership_id=membership_id,
            actor_type="user",
            request_id=request_id,
            trace_id=request.headers.get("Traceparent"),
        )
        return self.get_response(request)

    @staticmethod
    def _bearer_token(request) -> str | None:
        value = request.headers.get("Authorization", "")
        scheme, _, token = value.partition(" ")
        if scheme.lower() != "bearer" or not token.strip():
            return None
        return token.strip()
