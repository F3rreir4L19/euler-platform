
from __future__ import annotations

import json
import os
from pathlib import Path
from urllib.parse import unquote, urlparse

BASE_DIR = Path(__file__).resolve().parents[2]

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "phase0-spike-only")
DEBUG = os.environ.get("DJANGO_DEBUG", "0") == "1"
ALLOWED_HOSTS = ["*"]

INSTALLED_APPS = [
    "control_plane",
    "runtime",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "tenancy.middleware.TenantContextMiddleware",
]

ROOT_URLCONF = "spike_rls.urls"
WSGI_APPLICATION = "spike_rls.wsgi.application"
ASGI_APPLICATION = "spike_rls.asgi.application"

USE_TZ = True
TIME_ZONE = "UTC"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
APPEND_SLASH = False


def database_from_url(url: str) -> dict[str, object]:
    parsed = urlparse(url)
    if parsed.scheme not in {"postgres", "postgresql"}:
        raise ValueError("Only PostgreSQL URLs are supported by SPK-001")
    if not parsed.path or parsed.path == "/":
        raise ValueError("Database URL must include a database name")
    return {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": parsed.path.removeprefix("/"),
        "USER": unquote(parsed.username or ""),
        "PASSWORD": unquote(parsed.password or ""),
        "HOST": parsed.hostname or "localhost",
        "PORT": str(parsed.port or 5432),
        "CONN_MAX_AGE": int(os.environ.get("DJANGO_CONN_MAX_AGE", "60")),
        "CONN_HEALTH_CHECKS": True,
    }


TOKEN_DEFAULTS = {
    "token-a": "10000000-0000-0000-0000-000000000001",
    "token-b": "20000000-0000-0000-0000-000000000002",
    "token-outsider": "30000000-0000-0000-0000-000000000003",
}

SPIKE_IDENTITY_TOKENS = json.loads(
    os.environ.get("SPIKE_IDENTITY_TOKENS", json.dumps(TOKEN_DEFAULTS))
)
WORKER_ENVELOPE_SECRET = os.environ.get(
    "WORKER_ENVELOPE_SECRET", "phase0-worker-envelope-dev-secret-change-me"
)
WORKER_ENVELOPE_MAX_TTL_SECONDS = int(
    os.environ.get("WORKER_ENVELOPE_MAX_TTL_SECONDS", "300")
)

LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "standard": {
            "format": "%(levelname)s %(name)s request_id=%(request_id)s %(message)s",
            "defaults": {"request_id": "-"},
        }
    },
    "handlers": {"console": {"class": "logging.StreamHandler", "formatter": "standard"}},
    "root": {"handlers": ["console"], "level": "INFO"},
}
