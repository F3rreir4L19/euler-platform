# C4 — System Context da Fase 0

```mermaid
flowchart LR
    maker[Usuário não técnico] -->|modela e publica configuração| platform[Plataforma Configurável — Fase 0]
    enduser[Usuário da aplicação] -->|usa formulário e lista publicados| platform
    developer[Desenvolvedor / arquiteto] -->|executa spikes e revisa evidências| platform
    platform -->|dados, releases e RLS| pg[(PostgreSQL real)]
    platform -->|telemetria experimental| obs[Logs e resultados locais]
```

## Escopo

A Fase 0 simula somente as jornadas necessárias para validar tenancy, dados dinâmicos, publicação e rendering. Serviços comerciais externos não fazem parte do sistema em teste.
