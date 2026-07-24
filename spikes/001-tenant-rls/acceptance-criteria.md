# Critérios de aceite

## Escopo mínimo

- Tenant, Membership simplificado, Application e RuntimeRecord.
- Roles migration owner e runtime.
- USING e WITH CHECK testados separadamente.
- HTTP, SQL direto, bulk, worker e A/B/A.

## Fora do escopo

- Authorization engine completo.
- Dados dinâmicos completos.
- Infraestrutura de produção.

## Saídas obrigatórias

- SQL das policies.
- Contrato TenantContext validado.
- TST-001–004.
- Relatório de pooling.
- Recomendação ao ADR-003.
