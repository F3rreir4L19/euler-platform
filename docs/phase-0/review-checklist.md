# Checklist de revisão do gate M1

## Produto e premissas

- [ ] AS-01–AS-12 revisadas.
- [ ] Dúvidas bloqueantes marcadas com owner e prazo.
- [ ] Três aplicações de referência aprovadas.

## Arquitetura

- [ ] ADR-001 e ADR-002 possuem fronteiras testáveis.
- [ ] C4 e context map não antecipam serviços fora da Fase 0.
- [ ] Kernel mínimo não virou depósito compartilhado.
- [ ] ADR-004 preserva JSONB como verdade e FieldIndex reconstruível.
- [ ] ADR-005 separa autoria de runtime.
- [ ] ADR-006 aplica FieldMask/QueryScope antes do SQL.

## Segurança

- [ ] ADR-003 revisado por alguém responsável por segurança/tenancy.
- [x] Kill criteria do SPK-001 aceitos.
- [x] Role runtime nunca será owner/BYPASSRLS.
- [x] Dataset é 100% sintético.
- [ ] Logs e audit minimizam dados.

## Execução

- [x] Ambiente PostgreSQL real será usado.
- [x] Critérios de aceite e falsificação do SPK-001 estão claros.
- [ ] Responsável pelo relatório do spike definido.
- [x] Data de expiração do spike aceita.

## Aprovação

- Produto: __________________  Data: __________
- Arquitetura: ______________  Data: __________
- Segurança: _________________  Data: __________

## Registro de execução

- Implementação do harness autorizada pelo owner do projeto em 24/07/2026.
- Revisão formal de Segurança e execução empírica continuam pendentes; nenhuma assinatura foi presumida.
