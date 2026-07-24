# Aplicação de referência A — Solicitações internas

Papel: **walking skeleton principal**.

## Objetos

- Solicitação
- Categoria
- Departamento
- Comentário

## Campos representativos

Título, prioridade, prazo, solicitante, responsável e status.

## Pressões arquiteturais

- ownership e equipe;
- estados simples;
- formulário e lista schema-driven;
- filtros tipados;
- autorização por campo e query;
- tarefa humana futura sem implementá-la na Fase 0.

## Jornada da Fase 0

1. Tenant A cria uma aplicação.
2. Cria ObjectType `request` e FieldSpecs.
3. Publica ReleaseBundle v1.
4. Runtime renderiza formulário e lista.
5. Usuário cria e consulta records.
6. Tenant B não acessa qualquer dado de A.
