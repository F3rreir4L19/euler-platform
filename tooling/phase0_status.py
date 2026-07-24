from __future__ import annotations

import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
status = json.loads((root / 'docs/phase-0/status.json').read_text(encoding='utf-8'))
print(json.dumps(status, ensure_ascii=False, indent=2))
