# ADR-006 — REST/OpenAPI e query language restrita

- **Status:** Proposed
- **Data:** 2026-07-24
- **Owners:** Arquitetura; revisar com Segurança/Produto quando aplicável
- **Evidências:** ainda não coletadas
- **Dependências:** ADR-004 e ADR-005.

## Pergunta

Como expor operações e consultas dinâmicas sem permitir SQL/GraphQL arbitrário, DoS ou bypass de autorização por campo?

## Contexto

A plataforma precisa filtrar e ordenar por campos configuráveis. Um contrato irrestrito permite consultas caras, paths maliciosos e vazamento por filtros, erros ou exports.

## Opções consideradas

- Endpoints específicos por objeto.
- GraphQL público arbitrário.
- REST genérico com parâmetros livres.
- REST/OpenAPI para commands/resources + Query AST tipada e limitada.

## Decisão proposta

REST/OpenAPI é o contrato principal. SearchRecords recebe AST versionada, operadores permitidos por tipo, paginação obrigatória, limites de profundidade/expansão e cost budget. QueryScope e FieldMask entram antes da compilação SQL.

## Consequências esperadas

As consequências abaixo são uma elaboração operacional provisória da decisão e devem ser revisadas após o experimento.

### Positivas

- Contrato controlável e observável.
- Autorização aplicada antes do SQL.
- Paginação e custo previsíveis.

### Negativas / custos

- Linguagem própria exige versionamento.
- Custo estimado pode divergir do real.
- Alguns relatórios precisarão read model especializado.

## Riscos a atacar

- RSK-02 autorização.
- RSK-05 Query DoS.
- RSK-14 logging.
- RSK-18 UX.

## Experimento de validação

Implementar subset da AST no SPK-002 e testar operadores válidos, campos não autorizados, nesting excessivo, sort não indexado, cursor e payload malformado.

## Evidência a coletar

Planos SQL, custo calculado versus real, taxa de rejeição, mensagens sem vazamento, contrato OpenAPI e golden files.

## Critérios de aceite

- [ ] Nenhum path/operator arbitrário chega ao SQL.
- [ ] Campos sem capability ou autorização são rejeitados.
- [ ] Consultas sem paginação ou fora do orçamento falham antes de executar.
- [ ] A mesma AST serve HTTP e export futuro.

## Condição de revisão

Quando consumidores precisarem de composição não representável por REST+AST ou read models justificarem API especializada.

## Resultado

Preencher após o experimento:

- decisão: `Accepted | Rejected | Superseded | Proposed — blocked`;
- links de evidência;
- limites confirmados;
- consequências observadas;
- backlog obrigatório.
