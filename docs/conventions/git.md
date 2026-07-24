# Convenções de Git

## Formato

```text
<tipo>: <descrição imperativa curta>
```

Tipos usados nesta fase: `chore`, `docs`, `test`, `spike`, `perf`.

## Regras

- Um commit de spike informa a hipótese que tenta falsificar.
- Não misturar decisão documental e experimento grande.
- Resultados de benchmark precisam registrar ambiente e seed.
- Falha estrutural não é escondida por `xfail` permanente; deve alterar gate ou ADR.
- A branch principal preserva evidências reproduzíveis, não grandes outputs crus.
