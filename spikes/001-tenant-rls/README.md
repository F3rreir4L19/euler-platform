# SPK-001 — TenantContext, RLS e pooling

## Objetivo

Tentar falsificar a hipótese de que tabelas compartilhadas com PostgreSQL RLS, role de runtime não proprietária e `SET LOCAL` transacional impedem acesso cross-tenant mesmo quando a camada de aplicação esquece filtros.

## Estado

`implementation-in-progress`

Este commit introduz somente a estrutura mínima do experimento: Django, PostgreSQL, roles separadas, policies RLS, `TenantContext`, API mínima e envelope de worker. As suítes de falsificação entram no commit seguinte.

## Componentes

- `Tenant`, `Membership`, `Application` e `RuntimeRecord`;
- roles `phase0_owner` e `phase0_runtime`;
- `ENABLE` + `FORCE ROW LEVEL SECURITY`;
- policies separadas para leitura e escrita;
- resolução de membership por função `SECURITY DEFINER`;
- FK composta entre record e application do mesmo tenant;
- transação com `set_config(..., true)`;
- envelope HMAC de worker.

## Execução manual

```bash
cd spikes/001-tenant-rls
make static
make up
```

Este código é descartável e não constitui fundação de produção.
