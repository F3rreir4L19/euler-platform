# ADR-004 — Armazenamento híbrido: JSONB + links + índices tipados

- **Status:** Proposed
- **Data:** 2026-07-24
- **Owners:** Arquitetura; revisar com Segurança/Produto quando aplicável
- **Evidências:** ainda não coletadas
- **Dependências:** ADR-003.

## Pergunta

Como permitir evolução rápida de objetos sem transformar consultas, relações e agregações em um pântano EAV?

## Contexto

Objetos e campos mudam com frequência. DDL por clique cria custo operacional; JSONB puro não resolve ordenação, ranges e agregações; EAV enfraquece semântica e multiplica joins.

## Opções consideradas

- Tabela física por objeto.
- JSONB puro.
- EAV completo.
- Envelope relacional + JSONB + RecordLink + FieldIndex seletivo.

## Decisão proposta

Record usa envelope relacional e payload JSONB como fonte de verdade. Relações são materializadas em RecordLink. Campos filterable/sortable/groupable/searchable geram projeções tipadas reconstruíveis.

## Consequências esperadas

As consequências abaixo são uma elaboração operacional provisória da decisão e devem ser revisadas após o experimento.

### Positivas

- Flexibilidade sem DDL por clique.
- Relações com integridade explícita.
- Consulta tipada seletiva.

### Negativas / custos

- Write amplification para campos indexados.
- Compilador e rebuild de projeções aumentam complexidade.
- Quotas de capabilities serão necessárias.

## Riscos a atacar

- RSK-03 metadata/data.
- RSK-04 explosão de índices.
- RSK-05 Query DoS.
- RSK-15 migrations longas.

## Experimento de validação

SPK-002 compara JSONB direto, GIN, índice de expressão e FieldIndex em texto, data, decimal, enum, ordenação, relações e agregação simples.

## Evidência a coletar

p50/p95/p99, tamanho de índice, custo de escrita, EXPLAIN, taxa de atualização e inconsistências detectadas.

## Critérios de aceite

- [ ] Validação canônica antes da escrita.
- [ ] Filtro/ordenação só usam capabilities publicadas.
- [ ] FieldIndex é reconstruível e nunca fonte de verdade.
- [ ] Query compiler não concatena paths/casts do cliente.

## Condição de revisão

Quando hot objects, explosão de índices, agregações ou benchmarks demonstrarem limite do modelo.

## Resultado

Preencher após o experimento:

- decisão: `Accepted | Rejected | Superseded | Proposed — blocked`;
- links de evidência;
- limites confirmados;
- consequências observadas;
- backlog obrigatório.
