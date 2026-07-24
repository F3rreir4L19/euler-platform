# Hipótese

Workspace revisionado pode compilar bundles imutáveis e ativá-los atomicamente, inclusive sob falha injetada.

## Resultados que falsificam

- Runtime precisar ler workspace.
- Falha parcial alterar bundle ativo.
- Release publicado aceitar UPDATE.
