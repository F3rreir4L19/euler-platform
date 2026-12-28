# Comece aqui

## Estado atual

A Fase 0 está no marco M2.

O SPK-001 já possui implementação, roles PostgreSQL, policies RLS,
TenantContext, testes HTTP, testes SQL, teste de pooling e teste de worker.

A execução empírica contra PostgreSQL real ainda está pendente.

## Verifique o repositório

```bash
python3 tooling/validate_phase0.py
python3 tooling/phase0_status.py
git status --short
Leia antes de alterar
AGENTS.md
SPECS.md
ROADMAP.md
docs/phase-0/status.json
docs/task-plans/TASK-001-execute-spk001.md
docs/adr/ADR-003-multitenancy-rls.md
spikes/001-tenant-rls/README.md
Próxima ação

Executar TST-001–TST-004 em PostgreSQL real:

cd spikes/001-tenant-rls

make static
make test
make evidence
make down

Nenhum código deve ser alterado apenas para produzir uma suíte verde sem
antes registrar e analisar a falha original.

Gate

ADR-003 só poderá mudar de Proposed depois que:

não houver leitura ou escrita cross-tenant;
a role de runtime não possuir ownership nem BYPASSRLS;
ausência de contexto falhar fechado;
o teste A/B/A provar ausência de contaminação no pool;
workers rejeitarem envelopes inválidos;
evidências forem revisadas.
