
from __future__ import annotations

import os
import sys
import time

import psycopg

url = os.environ.get("PHASE0_RUNTIME_DATABASE_URL")
if not url:
    raise SystemExit("PHASE0_RUNTIME_DATABASE_URL is required")

last_error: Exception | None = None
for _ in range(60):
    try:
        with psycopg.connect(url, connect_timeout=2) as connection:
            connection.execute("SELECT 1")
        print("database is ready")
        sys.exit(0)
    except Exception as exc:  # pragma: no cover - utility script
        last_error = exc
        time.sleep(1)

raise SystemExit(f"database did not become ready: {last_error}")
