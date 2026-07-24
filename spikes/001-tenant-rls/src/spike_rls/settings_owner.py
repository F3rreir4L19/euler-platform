
from __future__ import annotations

import os

from .settings_base import *  # noqa: F403
from .settings_base import database_from_url

DATABASES = {
    "default": database_from_url(
        os.environ.get(
            "PHASE0_OWNER_DATABASE_URL",
            "postgresql://phase0_owner:owner_dev_only@localhost:55432/phase0",
        )
    )
}
