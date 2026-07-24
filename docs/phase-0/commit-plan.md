# Sequência de commits da Fase 0

| # | Commit sugerido | Conteúdo / gate |
|---:|---|---|
| 00 | `chore: initialize phase-0 decision-pack repository` | README, licença, convenções, `/docs` e `/spikes`; sem código de produto. |
| 01 | `docs: freeze architecture-v0.1 and source register` | Documento-base, controle de versão e referências internas. |
| 02 | `docs: add assumptions and reference applications` | AS-01–AS-12 e critérios dos três sistemas. |
| 03 | `docs: add ADR-001 and ADR-002` | Estilo modular, context map e regras de dependência. |
| 04 | `docs: add ADR-003 and tenant threat model` | RLS, roles, TenantContext e cenários de abuso. |
| 05 | `docs: add ADR-004 and dynamic-data model` | Record, RecordLink, FieldIndex e capabilities. |
| 06 | `docs: add ADR-005 and publication model` | Workspace, release, bundle, publication e rollback. |
| 07 | `docs: add ADR-006 and query AST contract` | Operadores, custo, paginação e field/query scope. |
| 08 | `test: add architecture and experiment harness` | Validador documental, estrutura dos spikes e relatório padrão. |
| 09 | `spike: create tenant RLS schema and runtime roles` | Somente estrutura mínima do SPK-001. |
| 10 | `test: add tenant isolation and pooling matrix` | HTTP/SQL/task/context residual. |
| 11 | `spike: add dynamic record and link storage` | Record JSONB e RecordLink. |
| 12 | `spike: add typed field index and query compiler subset` | Capabilities, AST e projeções. |
| 13 | `perf: add deterministic million-record dataset` | Gerador sintético e seeds versionadas. |
| 14 | `spike: add workspace release and bundle publication` | SPK-003 com falhas injetáveis. |
| 15 | `spike: add React schema renderer and registry` | SPK-004 sem editor drag-and-drop. |
| 16 | `spike: integrate request-app walking skeleton` | Fluxo vertical A/B. |
| 17 | `test: add cross-layer security and compatibility suites` | TST-001–014. |
| 18 | `perf: execute benchmark and store plans/results` | p50/p95/p99, EXPLAIN e tamanho de índices. |
| 19 | `docs: decide ADRs and update risk traceability` | Accepted/Rejected, evidências e restrições. |
| 20 | `docs: publish phase-0 final report and phase-1 backlog` | Go/no-go, descarte dos spikes e próximos passos. |
