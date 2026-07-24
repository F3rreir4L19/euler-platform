from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors: list[str] = []

required = [
    'README.md',
    'START_HERE.md',
    'docs/source/architecture-v0.1.docx',
    'docs/source/architecture-decision-pack-v0.1.docx',
    'docs/assumptions/assumption-register.md',
    'docs/architecture/c4-context.md',
    'docs/architecture/c4-containers.md',
    'docs/architecture/context-map.md',
    'docs/threat-model/phase-0-dfd.md',
    'docs/data/minimal-relational-model.md',
    'docs/contracts/tenant-context.md',
    'docs/contracts/release-bundle.md',
    'docs/contracts/query-ast.md',
    'docs/risks/traceability-matrix.md',
    'docs/tests/test-catalog.md',
]
required += [f'docs/adr/ADR-{i:03d}-' for i in range(1, 7)]

for item in required:
    if item.endswith('-'):
        if not list((ROOT / 'docs/adr').glob(Path(item).name + '*.md')):
            errors.append(f'Missing ADR prefix: {item}')
    elif not (ROOT / item).exists():
        errors.append(f'Missing: {item}')

for adr in sorted((ROOT / 'docs/adr').glob('ADR-*.md')):
    text = adr.read_text(encoding='utf-8')
    if '**Status:** Proposed' not in text and '**Status:** Accepted' not in text and '**Status:** Rejected' not in text:
        errors.append(f'ADR without allowed status: {adr.relative_to(ROOT)}')
    for heading in ['## Pergunta', '## Contexto', '## Decisão proposta', '## Experimento de validação', '## Critérios de aceite', '## Condição de revisão']:
        if heading not in text:
            errors.append(f'{adr.name} missing heading {heading}')

for spike in sorted((ROOT / 'spikes').glob('*')):
    if not spike.is_dir():
        continue
    for name in ['README.md', 'hypothesis.md', 'acceptance-criteria.md', 'expiration.md', 'report.md']:
        if not (spike / name).exists():
            errors.append(f'{spike.name} missing {name}')

status_path = ROOT / 'docs/phase-0/status.json'
try:
    status = json.loads(status_path.read_text(encoding='utf-8'))
    if status.get('product_code_allowed') is not False:
        errors.append('Phase 0 status unexpectedly allows product code.')
except Exception as exc:
    errors.append(f'Invalid status.json: {exc}')

source_register = (ROOT / 'docs/source/source-register.md').read_text(encoding='utf-8')
for source in ['architecture-v0.1.docx', 'architecture-decision-pack-v0.1.docx']:
    p = ROOT / 'docs/source' / source
    digest = hashlib.sha256(p.read_bytes()).hexdigest()
    if digest not in source_register:
        errors.append(f'SHA-256 mismatch/not registered for {source}')

# Basic secret-like guard. Deliberately conservative for this documentation-only repo.
secret_patterns = [
    re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),
    re.compile(r'AKIA[0-9A-Z]{16}'),
]
for path in ROOT.rglob('*'):
    if not path.is_file() or '.git' in path.parts or path.suffix.lower() in {'.docx', '.png', '.pdf', '.zip'}:
        continue
    text = path.read_text(encoding='utf-8', errors='ignore')
    for pattern in secret_patterns:
        if pattern.search(text):
            errors.append(f'Possible secret in {path.relative_to(ROOT)}')

if errors:
    print('PHASE0 VALIDATION: FAILED')
    for error in errors:
        print(f'- {error}')
    sys.exit(1)

print('PHASE0 VALIDATION: OK')
print(f'ADRs: {len(list((ROOT / "docs/adr").glob("ADR-*.md")))}')
print(f'Spikes: {len([p for p in (ROOT / "spikes").iterdir() if p.is_dir()])}')
