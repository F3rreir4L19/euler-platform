
from __future__ import annotations

import os

from .settings_base import *  # noqa: F403
from .settings_base import database_from_url

DATABASES = {
    "default": database_from_url(
        os.environ.get(
            "PHASE0_RUNTIME_DATABASE_URL",
            "postgresql://phase0_runtime:runtime_dev_only@localhost:55432/phase0",
        )
    )
}
