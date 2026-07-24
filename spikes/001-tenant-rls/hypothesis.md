# Hipótese

Tabelas compartilhadas com RLS, role de runtime não proprietária e SET LOCAL em transação falham fechado e não deixam contexto residual.

## Resultados que falsificam

- Qualquer leitura ou escrita cross-tenant.
- Worker depender de middleware HTTP.
- Runtime exigir role privilegiada.
- Pool preservar tenant anterior.
