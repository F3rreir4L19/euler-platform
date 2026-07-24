# Comece aqui

## 1. Verifique o repositório

```bash
python tooling/validate_phase0.py
```

O validador deve terminar com `PHASE0 VALIDATION: OK`.

## 2. Revise o gate M1

A documentação está pronta, mas a revisão formal ainda precisa ser registrada:

- [ ] Assumptions AS-01–AS-12 aceitas ou alteradas por Produto/Arquitetura.
- [ ] ADR-001 e ADR-002 revisadas.
- [ ] ADR-003 e threat model revisados por Segurança/Arquitetura.
- [ ] ADR-004 a ADR-006 revisadas.
- [ ] C4, DFD e contratos mínimos coerentes.
- [ ] Critérios de kill do SPK-001 aceitos antes de escrever código.

Use `docs/phase-0/review-checklist.md`.

## 3. Próxima mudança permitida

O próximo commit é:

```text
09 spike: create tenant RLS schema and runtime roles
```

Ele deve viver apenas em `spikes/001-tenant-rls/` e conter a estrutura mínima para provar ou falsificar ADR-003. Não copie código do spike para uma futura Fase 1 sem revisão explícita.

## 4. O SPK-001 deve provar

- role de runtime não proprietária e sem `BYPASSRLS`;
- `ENABLE ROW LEVEL SECURITY` e `FORCE ROW LEVEL SECURITY`;
- políticas `USING` e `WITH CHECK`;
- `SET LOCAL app.tenant_id` dentro da transação;
- falha fechada sem contexto;
- ausência de contaminação A/B/A no pool;
- rejeição de worker sem envelope válido;
- zero leitura ou escrita cross-tenant sob SQL direto.
