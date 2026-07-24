# Catálogo de testes da Fase 0

| ID | Suite | Critério |
|---|---|---|
| TST-001 | Tenant matrix HTTP | A acessa A; A não acessa B; ausência de tenant falha fechado. |
| TST-002 | Tenant matrix SQL | Role runtime sob SQL direto continua isolada. |
| TST-003 | Pooling contamination | Alternância A/B/A não preserva setting. |
| TST-004 | Worker context | Envelope ausente/adulterado é rejeitado. |
| TST-005 | Record validation | Payload inválido não persiste. |
| TST-006 | Relation integrity | Cross-tenant/cardinalidade/deletion falham. |
| TST-007 | Query authorization | Campo invisível não aparece em select/filter/sort/erro. |
| TST-008 | Query abuse | Profundidade, operador, sort e custo são limitados. |
| TST-009 | Publication atomicity | Falha parcial não muda bundle ativo. |
| TST-010 | Release immutability | Release/bundle não pode ser alterado. |
| TST-011 | Visual compatibility | Schema v1 sobrevive a refatoração e migrator. |
| TST-012 | Architecture boundaries | Import/ORM/sinal/shared-utils proibidos falham. |
| TST-013 | Optimistic concurrency | Versão antiga retorna conflito. |
| TST-014 | Audit minimization | Correlação sem secrets/payload integral. |
