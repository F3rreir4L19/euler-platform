# C4 — Containers provisórios da Fase 0

```mermaid
flowchart TB
    subgraph browser[Trust boundary: navegador]
      runtime[React schema renderer]
    end

    subgraph app[Trust boundary: processo experimental]
      api[Django API / application services]
      worker[Worker mínimo para teste de contexto]
      compiler[Metadata / publication compiler]
    end

    subgraph data[Trust boundary: PostgreSQL]
      pg[(PostgreSQL)]
      rls[Policies RLS]
    end

    runtime -->|REST / Query AST| api
    api --> compiler
    api --> pg
    worker --> pg
    rls --- pg
```

Containers são provisórios. A Fase 0 não decide topologia de produção.
