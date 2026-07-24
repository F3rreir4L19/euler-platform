# Plataforma Empresarial Configurável — Fase 0

Repositório operacional do **Architecture Decision Pack da Fase 0**.

A Fase 0 existe para testar decisões estruturais antes de criar a fundação do produto. Este repositório não é o produto, não possui compromisso de compatibilidade e não deve receber funcionalidades comerciais.

## Estado atual

- Arquitetura v0.1 congelada em `docs/source/`.
- Hipóteses AS-01–AS-12 registradas como **aceitas provisoriamente**.
- ADR-001 a ADR-006 em estado **Proposed**.
- Modelos C4, DFD e contratos mínimos preparados para revisão.
- Spikes documentados e prontos para execução.
- SPK-001 implementado com roles, RLS, TenantContext e TST-001–004; execução empírica contra PostgreSQL ainda pendente.

Consulte `docs/phase-0/status.json` e `START_HERE.md` antes de alterar qualquer arquivo.

## Objetivo da Fase 0

Validar, em três a cinco semanas, os riscos mais difíceis de reverter:

1. isolamento multi-tenant com PostgreSQL RLS e pooling;
2. armazenamento híbrido de records configuráveis;
3. publicação por releases e bundles imutáveis;
4. renderer React orientado a schema;
5. integração vertical com dois tenants;
6. comportamento sob um milhão de records sintéticos.

## Limites

Nesta fase, não construir:

- editor drag-and-drop;
- workflow completo;
- automações;
- plugins ou scripts de tenant;
- marketplace;
- SSO empresarial;
- relatórios arbitrários;
- infraestrutura de produção;
- Kubernetes, Kafka, Temporal, OpenFGA ou OpenSearch.

## Começo rápido

```bash
python tooling/validate_phase0.py
git log --oneline --decorate --reverse
```

Depois:

1. revisar `docs/assumptions/assumption-register.md`;
2. revisar ADR-001 a ADR-006;
3. preencher o checklist de `docs/phase-0/review-checklist.md`;
4. executar `make test` em `spikes/001-tenant-rls/` em um host com Docker para decidir o ADR-003.

## Regras de ouro

- Isolamento de tenant é invariante, não convenção.
- Runtime executa apenas releases publicados.
- Spikes são descartáveis; decisões, contratos e evidências são preservados.
- Nenhum ADR passa para `Accepted` sem experimento que tente falsificá-lo.
- Nenhum dado real de cliente entra em dataset ou benchmark.
