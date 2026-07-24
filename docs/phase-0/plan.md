# Plano da Fase 0

Objetivo: validar riscos irreversíveis e produzir evidência suficiente para decidir se a arquitetura v0.1 pode virar fundação de produto.

Duração-alvo: **três a cinco semanas**.

## Workstreams

| ID | Workstream | Finalidade | Saída |
|---|---|---|---|
| W0 | Premissas e casos de referência | Confirmar ou registrar lacunas de produto e compliance. | Assumption Register e critérios dos três casos. |
| W1 | ADRs e modelos | Formalizar decisões e fronteiras. | ADRs 001–006, C4, DFD, modelo relacional e contratos. |
| W2 | Tenancy/RLS | Provar isolamento sob request, SQL, pooling e worker. | SPK-001, matriz de isolamento e relatório. |
| W3 | Dados dinâmicos | Provar JSONB + links + FieldIndex e query restrita. | SPK-002 e benchmark parcial. |
| W4 | Publicação | Provar workspace, release, bundle, ativação e rollback. | SPK-003, diff e fingerprints. |
| W5 | Renderer React | Provar schema visual estável e registry. | SPK-004, formulário/lista acessíveis. |
| W6 | Integração | Unir o caminho vertical mínimo. | Walking skeleton end-to-end. |
| W7 | Benchmark e fechamento | Executar carga, abuso e revisão. | Relatório, rastreabilidade e go/no-go. |

## Não fazer

UI bonita, drag-and-drop, workflow completo, automações, plugins, scripts, marketplace, SSO empresarial, relatórios arbitrários ou infraestrutura de produção.

## Regra de descarte

Spikes não recebem compromisso de compatibilidade, migration ou manutenção. Apenas decisões, contratos e evidências aprovados seguem para a Fase 1.
