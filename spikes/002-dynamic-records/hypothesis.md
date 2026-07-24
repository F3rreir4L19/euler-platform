# Hipótese

JSONB como verdade, RecordLink explícito e FieldIndex reconstruível suportam filtros e ordenação previsíveis sem SQL dinâmico inseguro.

## Resultados que falsificam

- EAV se tornar necessário como fonte.
- FieldIndex ficar inconsistente sem detecção.
- Filtro autorizado exigir path/cast livre.
