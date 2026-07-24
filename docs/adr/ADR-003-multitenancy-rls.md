# ADR-003 — Tabelas compartilhadas + RLS + rota futura dedicada

- **Status:** Proposed
- **Data:** 2026-07-24
- **Owners:** Arquitetura; revisar com Segurança/Produto quando aplicável
- **Evidências:** ainda não coletadas
- **Dependências:** ADR-001 e ADR-002.

## Pergunta

Como obter isolamento forte e operação viável para muitos tenants sem multiplicar bancos ou schemas cedo demais?

## Contexto

O modelo compartilhado simplifica migrations e custo, mas torna vazamento cross-tenant um risco crítico. RLS falha quando a role é owner, possui BYPASSRLS ou reutiliza contexto residual.

## Opções consideradas

- Banco por tenant.
- Schema por tenant.
- Tabelas compartilhadas com filtros de aplicação.
- Tabelas compartilhadas com tenant_id, repositories obrigatórios e RLS; TenantDataLocator futuro.

## Decisão proposta

Usar tabelas compartilhadas com tenant_id NOT NULL, role de runtime não proprietária, ENABLE + FORCE RLS, políticas USING/WITH CHECK e SET LOCAL dentro de transação. TenantDataLocator começa com adapter compartilhado.

## Consequências esperadas

As consequências abaixo são uma elaboração operacional provisória da decisão e devem ser revisadas após o experimento.

### Positivas

- Migrations únicas.
- Boa densidade de tenants.
- Defesa no banco contra filtro esquecido.

### Negativas / custos

- Restore individual é mais complexo.
- Pooling e roles exigem testes rigorosos.
- Operações administrativas precisam caminho separado e auditado.

## Riscos a atacar

- RSK-01 vazamento cross-tenant.
- RSK-16 cache/revogação.
- RSK-17 restore por tenant.

## Experimento de validação

SPK-001 executa requests, SQL direto, bulk operations, pooling, tasks e alternância rápida entre dois tenants. Casos sem contexto e contexto adulterado precisam falhar fechado.

## Implementação experimental preparada

O harness descartável está em `spikes/001-tenant-rls/` e contém roles separadas, policies `USING`/`WITH CHECK`, função de resolução de membership, `TenantContext` transacional e as suítes TST-001–004. A existência do código não altera o status deste ADR; ele permanece `Proposed` até a execução em PostgreSQL real.

## Evidência a coletar

Matriz de isolamento; logs de role/policy; testes de contexto residual; planos SQL; comportamento de jobs administrativos.

## Critérios de aceite

- [ ] Zero leitura/escrita cross-tenant em todos os cenários.
- [ ] Role runtime não é owner e não possui BYPASSRLS.
- [ ] Conexão retorna ao pool sem tenant persistente.
- [ ] Worker sem envelope válido não executa.

## Condição de revisão

Quando residência, BYOK, restore individual, noisy-neighbor ou carga justificarem banco dedicado.

## Resultado

Preencher após o experimento:

- decisão: `Accepted | Rejected | Superseded | Proposed — blocked`;
- links de evidência;
- limites confirmados;
- consequências observadas;
- backlog obrigatório.
