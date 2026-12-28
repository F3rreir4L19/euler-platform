# TASK-001 — Executar e avaliar SPK-001

## Objetivo

Executar TST-001–TST-004 contra PostgreSQL real e capturar evidências
reproduzíveis para avaliar ADR-003.

## Documentos obrigatórios

- `AGENTS.md`
- `SPECS.md`
- `ROADMAP.md`
- `docs/phase-0/status.json`
- `docs/adr/ADR-003-multitenancy-rls.md`
- `docs/threat-model/phase-0-dfd.md`
- `docs/contracts/tenant-context.md`
- `spikes/001-tenant-rls/README.md`
- `spikes/001-tenant-rls/acceptance-criteria.md`

## Etapa 1 — Reconhecimento

Não alterar arquivos.

Executar:

```bash
git status --short --branch
python3 tooling/validate_phase0.py
python3 tooling/phase0_status.py
docker version
docker compose version

Relatar qualquer inconsistência antes de continuar.

Etapa 2 — Testes
cd spikes/001-tenant-rls

make static
make test

Caso qualquer teste falhe:

preservar saída original;
não alterar implementação;
identificar se a falha é de ambiente, harness, teste ou hipótese;
produzir relatório;
parar e solicitar decisão.
Etapa 3 — Evidências

Somente depois de make test passar:

make evidence
make down

Verificar:

evidence/pytest.txt
evidence/postgres-version.txt
evidence/roles.txt
evidence/policies.txt
evidence/pooling-a-b-a.txt
Etapa 4 — Avaliação

Comparar resultados com:

critérios de aceite;
kill criteria;
ADR-003;
threat model.
Alterações permitidas

Sem falhas:

evidências sanitizadas;
spikes/001-tenant-rls/report.md;
docs/task-reports/TASK-001.md;
documentação de estado, apenas quando sustentada por evidência.

Com falhas:

relatório e evidências da falha;
nenhuma correção de código nesta tarefa sem nova autorização.
Proibições
não afrouxar RLS;
não conceder BYPASSRLS;
não tornar runtime owner;
não adicionar skips;
não alterar critérios de aceite;
não declarar ADR aceito automaticamente;
não iniciar SPK-002;
não fazer commit sem autorização.
Definition of Done
ambiente registrado;
testes executados;
evidências capturadas;
resultado classificado como PASS, FAIL ou BLOCKED;
relatório produzido;
diff revisado;
validador da Fase 0 executado.
