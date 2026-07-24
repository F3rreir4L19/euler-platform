
# Hipótese

Tabelas compartilhadas com `tenant_id`, RLS, role de runtime não proprietária e `SET LOCAL` dentro de transação falham fechado e não deixam contexto residual no pool.

A seleção explícita de tenant só produz um `TenantContext` quando a identidade autenticada possui membership ativa. Workers recebem envelope assinado, curto e revalidado, sem depender do ciclo HTTP.

## Resultados que falsificam

- Qualquer leitura ou escrita cross-tenant.
- Header, URL ou payload conceder tenant sem membership ativa.
- Worker depender de middleware HTTP ou aceitar envelope adulterado/revogado.
- Runtime exigir role privilegiada.
- Pool preservar tenant anterior.
- Policy proteger `SELECT` mas permitir `INSERT`/`UPDATE` para outro tenant.
