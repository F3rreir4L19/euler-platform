# Euler Platform

**Um estudo de produto, projeto e arquitetura:** como seria uma plataforma
empresarial configurável — no espírito do Odoo, do ERPNext e do Frappe
Framework — se ela fosse desenhada desde o início como uma aplicação
*data-intensive*.

> 🚧 **Estudo em andamento (Fase 0).** Este repositório não é um produto nem
> pretende virar um. Ele registra decisões de arquitetura, hipóteses e
> experimentos descartáveis feitos para testar essas decisões.

## A pergunta

Plataformas como Odoo e ERPNext/Frappe permitem criar aplicações de negócio
(CRM, contratos, solicitações internas, atendimento) a partir de metadados:
tipos de registro, campos, relações e telas são configurados, não
programados. O que mudaria se esse tipo de plataforma fosse pensado a partir
dos dados — volume, isolamento entre clientes, evolução de schema, consultas
e dados derivados — em vez de partir do ORM e das telas?

O estudo responde a essa pergunta com decisões explícitas (ADRs), riscos
rastreados e spikes que tentam **refutar** cada decisão antes de aceitá-la.

## Inspiração: *Designing Data-Intensive Applications*

O desenho se apoia nos conceitos do livro *Designing Data-Intensive
Applications*, de Martin Kleppmann. Cada decisão abaixo foi pensada a partir
de um desses temas:

| Tema do livro | Como aparece aqui |
| --- | --- |
| Modelos de dados (relacional × documento) | Registros configuráveis com envelope relacional e payload JSONB como fonte da verdade, relações materializadas e projeções tipadas para filtros e ordenação ([ADR-004](docs/adr/ADR-004-dynamic-data-storage.md)). |
| Codificação e evolução de schema | Cada registro aponta para a versão de schema que o criou; o runtime só executa releases publicados e imutáveis ([ADR-005](docs/adr/ADR-005-release-publication.md)). |
| Transações e isolamento | Isolamento multi-tenant como invariante do banco: tabelas compartilhadas com `tenant_id`, Row-Level Security forçada e contexto definido com `SET LOCAL` dentro da transação ([ADR-003](docs/adr/ADR-003-multitenancy-rls.md)). |
| Particionamento | `tenant_id` como chave natural de partição, com rota futura para tenants grandes em banco dedicado ([ADR-003](docs/adr/ADR-003-multitenancy-rls.md)). |
| Dados derivados, outbox e idempotência | Monólito modular com eventos de domínio e outbox; projeções e índices são reconstruíveis a partir da fonte da verdade; consumidores assíncronos idempotentes ([ADR-001](docs/adr/ADR-001-modular-monolith.md)). |
| Consultas e seus limites | API REST/OpenAPI com uma Query AST restrita: operadores por tipo, paginação obrigatória, limites de profundidade e orçamento de custo ([ADR-006](docs/adr/ADR-006-rest-query-ast.md)). |
| Confiabilidade, escalabilidade e manutenibilidade | Benchmark com um milhão de registros sintéticos medindo p50/p95/p99, tamanho de índice e *write amplification*; fronteiras de contexto explícitas ([ADR-002](docs/adr/ADR-002-bounded-contexts.md)). |

## O que já existe

- **Arquitetura v0.1** e o **Architecture Decision Pack** da Fase 0, em
  [`docs/source/`](docs/source/) (documentos congelados).
- **Seis ADRs** em [`docs/adr/`](docs/adr/), todos ainda `Proposed`.
- Registro de hipóteses, modelos C4, mapa de contextos, modelo relacional
  mínimo, threat model (DFD), matriz de riscos e catálogo de testes em
  [`docs/`](docs/).
- **SPK-001 — isolamento por tenant com RLS e pooling**
  ([`spikes/001-tenant-rls/`](spikes/001-tenant-rls/)): Django + PostgreSQL com
  roles separadas, políticas RLS, `TenantContext`, testes HTTP e SQL, teste de
  contaminação entre conexões do pool e teste de worker. A execução contra um
  PostgreSQL real ainda está pendente.
- Spikes 002 a 005 (armazenamento dinâmico, publicação, renderer React e
  walking skeleton) documentados e bloqueados até a avaliação do SPK-001.

O andamento detalhado está em [`ROADMAP.md`](ROADMAP.md) e em
[`docs/phase-0/status.json`](docs/phase-0/status.json).

## Fora do escopo

Editor drag-and-drop, workflows completos, automações, plugins ou scripts de
tenant, marketplace, SSO empresarial, relatórios arbitrários, infraestrutura de
produção e peças como Kubernetes, Kafka, Temporal, OpenFGA ou OpenSearch.

## Como explorar

```bash
python tooling/validate_phase0.py   # valida a estrutura da Fase 0
python tooling/phase0_status.py     # mostra o marco atual
```

Para rodar o SPK-001 é preciso Docker:

```bash
cd spikes/001-tenant-rls
make static   # testes estáticos, sem banco
make test     # testes contra PostgreSQL real
make down
```

Ordem de leitura sugerida: este README, [`SPECS.md`](SPECS.md),
[`docs/assumptions/assumption-register.md`](docs/assumptions/assumption-register.md),
os ADRs e o README do spike.

## Regras do estudo

- Isolamento de tenant é invariante, não convenção.
- O runtime executa apenas releases publicados.
- Spikes são descartáveis; decisões, contratos e evidências são preservados.
- Nenhum ADR passa para `Accepted` sem um experimento que tente refutá-lo.
- Nenhum dado real de cliente entra em datasets ou benchmarks.

## Sobre o desenvolvimento

Os documentos de arquitetura foram elaborados com apoio de IA, e o fluxo de
trabalho com agentes está descrito em [`AGENTS.md`](AGENTS.md) e
[`docs/AI_WORKFLOW.md`](docs/AI_WORKFLOW.md).

Odoo, ERPNext e Frappe são citados apenas como referência; este estudo não tem
relação com esses projetos.

## Licença

MIT — veja [`LICENSE`](LICENSE).
