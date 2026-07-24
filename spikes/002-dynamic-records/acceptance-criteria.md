# Critérios de aceite

## Escopo mínimo

- text, integer, decimal, boolean, date, choice e relation.
- Comparar scan, GIN, expressão e FieldIndex.
- Query AST limitada.
- Medição de leitura e escrita.

## Fora do escopo

- Relatórios arbitrários.
- Read models definitivos.
- Hot-object promotion.

## Saídas obrigatórias

- TST-005–008 e TST-013.
- Benchmark parcial.
- EXPLAIN e tamanho de índice.
- Recomendação ADR-004/006.
