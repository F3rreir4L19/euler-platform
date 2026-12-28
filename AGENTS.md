# Euler Platform — Instruções para agentes

## Identidade do projeto

`euler-platform` é um estudo de produto, projeto e arquitetura: uma
reimaginação de plataformas empresariais configuráveis (como Odoo e
ERPNext/Frappe) pensada como aplicação data-intensive.

O repositório está na Fase 0: descoberta arquitetural e spikes descartáveis.
Ele não é um produto comercial.

## Ordem obrigatória de leitura

Antes de alterar qualquer arquivo, leia nesta ordem:

1. `docs/phase-0/status.json`
2. `START_HERE.md`
3. `SPECS.md`
4. `ROADMAP.md`
5. o arquivo de tarefa ativo em `docs/task-plans/`
6. os ADRs e contratos citados pela tarefa
7. o README do spike envolvido

Os documentos DOCX em `docs/source/` são fontes arquiteturais congeladas.
Não os altere.

Em caso de conflito, a ordem de autoridade é:

1. tarefa ativa;
2. ADR aceito;
3. `docs/phase-0/status.json`;
4. `SPECS.md`;
5. `ROADMAP.md`;
6. outros documentos.

Conflitos devem ser relatados. Não os reconcilie silenciosamente.

## Estado atual

- Marco ativo: M2.
- SPK-001 está implementado, mas ainda não foi executado contra PostgreSQL real.
- ADR-003 permanece `Proposed`.
- Código de produto continua proibido.
- O próximo objetivo é executar TST-001–TST-004 e capturar evidências.

## Invariantes

- Isolamento de tenant é obrigatório.
- Ausência de TenantContext deve falhar fechado.
- Runtime executa somente releases publicados.
- Nenhum ADR vira `Accepted` sem evidência.
- Spikes são descartáveis.
- Dados reais de clientes são proibidos.
- Secrets não entram em código, logs, fixtures ou documentação.
- Falhas não podem ser escondidas por skips ou xfails permanentes.
- Não alterar escopo sem aprovação explícita.

## Protocolo de trabalho

Para cada tarefa:

1. leia a especificação;
2. inspecione o estado do Git;
3. apresente um plano curto;
4. execute apenas a tarefa definida;
5. rode os testes exigidos;
6. registre comandos e resultados;
7. atualize o relatório da tarefa;
8. revise o diff;
9. pare antes do commit, salvo autorização explícita.

Não misture correção, refatoração e documentação não relacionada.

## Regras de modificação

- Prefira mudanças pequenas e reversíveis.
- Não reescreva arquivos inteiros sem necessidade.
- Não faça formatação massiva.
- Não adicione dependência de produção sem aprovação.
- Não altere ADR, gate ou critério de aceite apenas para fazer um teste passar.
- Não corrija um teste falho antes de registrar a falha original.
- Não copie código de spike para código de produto.
- Não use imports internos entre futuros bounded contexts.

## Segurança operacional

Nunca execute sem autorização explícita:

- `sudo`;
- `git reset --hard`;
- `git clean`;
- `rm -rf` fora do diretório específico do experimento;
- remoção de volumes Docker não pertencentes ao projeto;
- alteração de firewall;
- alteração de usuários ou grupos;
- publicação remota;
- push forçado;
- comandos fora de `euler-platform`.

Não use `--yolo`, `danger-full-access` ou equivalentes.

O acesso à rede deve ocorrer apenas quando necessário para instalar ou baixar
dependências declaradas.

## Comandos básicos

Na raiz:

```bash
python3 tooling/validate_phase0.py
python3 tooling/phase0_status.py
git status --short
git diff --check


SPK-001:
cd spikes/001-tenant-rls
make static
make test
make evidence
make down


Git
Formato:
<tipo>: <descrição imperativa curta>

Tipos da Fase 0:

* chore
* docs
* test
* spike
* perf

Use commits pequenos. Não faça amend, rebase ou force push sem ordem explícita.

Definition of Done

Uma tarefa só está concluída quando:

critérios de aceite foram avaliados;
comandos executados foram registrados;
testes relevantes passaram ou a falha foi documentada;
não existem alterações fora do escopo;
git diff --check passa;
python3 tooling/validate_phase0.py passa;
relatório da tarefa foi criado ou atualizado;
riscos e limitações foram declarados.
Code Review Rules

Na revisão, priorize:

vazamento cross-tenant;
bypass de autorização;
falha aberta sem contexto;
perda ou corrupção de dados;
divergência entre ADR e implementação;
testes que passam sem exercitar a hipótese;
comandos destrutivos;
acoplamento que torne o spike código de produção por acidente.

Não trate preferência de estilo como prioridade superior a segurança ou
correção funcional.
