# Estado atual

Data de referência: 24 de julho de 2026.

## Git

- branch importada: `main`
- HEAD importado: `d1c9072`
- tag: `phase0-spk001-ready`

## Fase

- fase: Fase 0
- marco: M2
- estado: SPK-001 implementado, execução pendente
- ADR-003: Proposed
- código de produto permitido: não

## Próxima ação

Executar e tentar falsificar a hipótese do SPK-001 em PostgreSQL real.

## Regra de parada

Qualquer leitura ou escrita cross-tenant é kill criterion.

Qualquer falha deve ser registrada antes de alterações na implementação.
