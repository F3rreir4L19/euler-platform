# Dataset sintético — um milhão de records

- Tenant A: 900.000 records.
- Tenant B: 100.000 records.
- ObjectTypes: `request`, `opportunity`, `contract`.
- Tipos: text, choice, decimal, date, boolean, owner/team e 1–2 relações.
- Parte dos campos é filterable/sortable; parte deliberadamente não indexada.
- Seeds precisam ser determinísticas e versionadas.
- Nenhum dado real ou semelhante a cliente real.

## Métricas

p50, p95, p99, throughput, tamanho de índice, write amplification, CPU/IO, rows scanned e planning time.

## Comparações

JSONB scan, GIN, índice de expressão e FieldIndex tipado.
