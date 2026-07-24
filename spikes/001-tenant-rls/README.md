# SPK-001 — TenantContext, RLS e pooling

## Objetivo

Provar que tabelas compartilhadas com RLS, role correta e TenantContext transacional impedem acesso cross-tenant mesmo quando uma camada esquece o filtro.

## Estado

`not-started` — documentação pronta; código ainda não criado.

## Arquivos

- `hypothesis.md`: hipótese e falsificação.
- `acceptance-criteria.md`: gates objetivos.
- `expiration.md`: política de descarte.
- `report.md`: relatório preenchido durante o experimento.

## Regra

Este diretório é descartável. Não possui compromisso de API, migrations ou compatibilidade com a Fase 1.
