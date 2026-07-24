
# Critérios de aceite

## Escopo mínimo

- Tenant, Membership simplificado, Application e RuntimeRecord.
- Roles `phase0_owner` e `phase0_runtime`.
- `USING` e `WITH CHECK` testados separadamente.
- HTTP, SQL direto, bulk/escrita direta, worker e alternância A/B/A.

## Gates objetivos

- [ ] TST-001: A acessa A; A não lê ou altera B; ausência de tenant falha fechado.
- [ ] TST-002: SQL direto sob `phase0_runtime` continua isolado.
- [ ] TST-003: conexão física reutilizada em A/B/A não preserva `app.tenant_id`.
- [ ] TST-004: envelope ausente, adulterado, expirado ou revogado é rejeitado.
- [ ] `phase0_runtime` não é owner, superuser, `CREATEROLE`, `CREATEDB` ou `BYPASSRLS`.
- [ ] RLS está habilitado e forçado em `catalog_application` e `runtime_record`.
- [ ] Runtime não possui `SELECT` direto em membership/tenant.
- [ ] FK composta impede associar record a application de outro tenant.

## Fora do escopo

- Authorization engine completo.
- Dados dinâmicos completos.
- Infraestrutura de produção.
- Autenticação real.

## Saídas obrigatórias

- SQL das policies em `sql/rls.sql`.
- Contrato `TenantContext` validado.
- TST-001–004 executados contra PostgreSQL real.
- Relatório de pooling com PID da conexão e A/B/A.
- Recomendação ao ADR-003.
