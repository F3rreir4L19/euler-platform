# Query AST — contrato inicial

## Limites

| Elemento | Regra inicial |
|---|---|
| Filtro | Árvore AND/OR, profundidade máxima 4 e até 20 predicados. |
| Operadores | `eq/ne/in` para choice/text; `lt/lte/gt/gte/between` para date/number; `contains` apenas em searchable. |
| Ordenação | Máximo 3 campos; somente sortable; desempate por `record_id`. |
| Relações | Uma expansão e um hop no spike. |
| Paginação | Cursor obrigatório; padrão 50 e máximo 200. |
| Seleção | Somente campos do FieldMask e existentes no release. |
| Custo | Score por predicado, sort, relação, agregação e ausência de índice. |
| Timeout | Statement timeout específico da role/query. |

## Exemplo

```json
{
  "version": 1,
  "objectType": "request",
  "select": ["title", "status", "due_date"],
  "where": {
    "and": [
      {"field": "status", "op": "eq", "value": "open"},
      {"field": "due_date", "op": "between", "value": ["2026-07-01", "2026-08-01"]}
    ]
  },
  "sort": [
    {"field": "due_date", "direction": "asc"},
    {"field": "record_id", "direction": "asc"}
  ],
  "page": {"limit": 50, "cursor": null}
}
```

## Ordem obrigatória de processamento

1. validar versão e forma da AST;
2. resolver release ativo;
3. aplicar QueryScope e FieldMask;
4. validar tipo e capabilities de cada campo;
5. calcular custo;
6. rejeitar consulta inválida/cara;
7. compilar SQL parametrizado;
8. executar sob TenantContext/RLS e timeout;
9. retornar apenas seleção autorizada.

## Erros

Mensagens não revelam valor, existência de campo oculto, ID de outro tenant ou plano SQL interno.
