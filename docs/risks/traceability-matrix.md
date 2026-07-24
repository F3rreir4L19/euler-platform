# Matriz de rastreabilidade de riscos

| Risco | Descrição | Cadeia de validação | Gate |
|---|---|---|---|
| RSK-01 | Vazamento cross-tenant | ADR-003 → SPK-001 → TST-001–004 | Zero acesso cruzado. |
| RSK-02 | Autorização incorreta | ADR-006 + futuro ADR-007 → SPK-002 → TST-007–008 | Field/query scope não vaza. |
| RSK-03 | Inconsistência metadata/data | ADR-004/005 → SPK-002/003 → TST-005,009,010 | Record valida contra release; ativação atômica. |
| RSK-04 | Explosão de índices | ADR-004 → SPK-002 → Q-02–Q-07 | Quota/custo e tamanho mensurados. |
| RSK-05 | Query/report DoS | ADR-006 → SPK-002 → TST-008 + Q-09 | Consulta cara rejeitada. |
| RSK-06 | Quebra de schema visual | ADR-005/006 + futuros 011/012 → SPK-004 → TST-011 | Schema v1 continua renderizável. |
| RSK-07 | Automação recursiva | Futuro ADR-009 → fora da Fase 0 | Não implementar automações. |
| RSK-08 | Workflow órfão | Futuro ADR-010 → fora da Fase 0 | Não implementar workflow. |
| RSK-09 | Escopo “construir tudo” | ADR-001/002 → todos → milestone gate | Non-goals preservados. |
| RSK-10 | Plugin/script malicioso | Futuro ADR-013 → fora da Fase 0 | Nenhum código de tenant. |
| RSK-11 | Lock-in fornecedor | ADR-001/006 → walking skeleton | Domínio não importa SDK externo. |
| RSK-12 | Monólito desorganizado | ADR-001/002 → TST-012 | Grafo acíclico e ownership. |
| RSK-13 | Custo operacional | ADR-001 → inventário | Sem K8s/Kafka/serviço extra. |
| RSK-14 | Auditoria vazar PII | ADR-003/006 → TST-014 | Logs/audit minimizados. |
| RSK-15 | Migrations longas | ADR-004/005 → SPK-003 | Sem DDL por clique; mudança classificada. |
| RSK-16 | Cache conceder acesso revogado | ADR-003/005 → SPK-001/003 | Chave inclui tenant/release/policy. |
| RSK-17 | Restore por tenant inviável | ADR-003 → análise | Limite do tier documentado. |
| RSK-18 | UX low-code incompreensível | ADR-005/006 → SPK-004 | Teste com 3–5 usuários. |
