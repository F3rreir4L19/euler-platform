# Context map mínimo da Fase 0

```mermaid
flowchart LR
    ITG[Identity & Tenant Governance]
    MP[Metadata & Publishing]
    DDR[Dynamic Data Runtime]
    ER[Experience Runtime]
    AUTH[Authorization Port mínima]
    AUD[Audit capability]

    ITG -->|TenantContext validado| MP
    ITG -->|TenantContext validado| DDR
    ITG -->|TenantContext validado| ER
    MP -->|SchemaRelease / ReleaseBundle| DDR
    MP -->|Experience schema compilado| ER
    ER -->|commands e Query AST| DDR
    AUTH -->|FieldMask / QueryScope| DDR
    AUTH -->|ações permitidas| ER
    AUD -. eventos mínimos .-> ITG
    AUD -. eventos mínimos .-> MP
    AUD -. eventos mínimos .-> DDR
```

## Regras

- Nenhum contexto importa internals de outro.
- Nenhum contexto consulta tabela de outro como API.
- Audit é capacidade transversal com schema mínimo e sem payload sensível integral.
- Authorization na Fase 0 é uma porta estreita; não antecipa o engine definitivo.
