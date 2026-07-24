# Modelo relacional mínimo da Fase 0

## Ownership e invariantes

| Tabela / artefato | Contexto dono | Invariantes |
|---|---|---|
| `tenant`, `membership` | Identity & Tenant Governance | tenant explícito; membership não concede acesso externo. |
| `application` | Metadata & Publishing no spike | chave única por tenant; não compartilha records. |
| `schema_workspace` + drafts | Metadata & Publishing | mutável, revisionado, nunca consumido pelo runtime. |
| `schema_release` | Metadata & Publishing | snapshot imutável com fingerprint. |
| `release_bundle`, `publication` | Metadata & Publishing | bundle imutável; ativação atômica e auditada. |
| `runtime_record` | Dynamic Data Runtime | tenant obrigatório; payload valida contra release; version otimista. |
| `runtime_record_link` | Dynamic Data Runtime | source/target no mesmo tenant; cardinalidade validada. |
| `runtime_field_index` | Dynamic Data Runtime | projeção tipada reconstruível; não fonte de verdade. |
| `audit_entry` | Audit capability | append-only lógico; minimização de dados. |

## Diagrama

```mermaid
erDiagram
    TENANT ||--o{ MEMBERSHIP : has
    TENANT ||--o{ APPLICATION : owns
    APPLICATION ||--o{ SCHEMA_WORKSPACE : edits
    APPLICATION ||--o{ SCHEMA_RELEASE : publishes
    SCHEMA_RELEASE ||--o{ RELEASE_BUNDLE : referenced_by
    APPLICATION ||--o{ PUBLICATION : activates
    RELEASE_BUNDLE ||--o{ PUBLICATION : active
    TENANT ||--o{ RUNTIME_RECORD : owns
    SCHEMA_RELEASE ||--o{ RUNTIME_RECORD : validates
    RUNTIME_RECORD ||--o{ RUNTIME_RECORD_LINK : source
    RUNTIME_RECORD ||--o{ RUNTIME_RECORD_LINK : target
    RUNTIME_RECORD ||--o{ RUNTIME_FIELD_INDEX : projects
```

## `runtime_record`

Campos mínimos:

- `id UUID`;
- `tenant_id UUID NOT NULL`;
- `application_id UUID NOT NULL`;
- `object_type_key TEXT NOT NULL`;
- `schema_release_id UUID NOT NULL`;
- `data JSONB NOT NULL`;
- `state_key TEXT NULL`;
- `owner_principal_id UUID NULL`;
- `team_id UUID NULL`;
- `version BIGINT NOT NULL`;
- timestamps e soft-delete experimental.

## `runtime_record_link`

- `tenant_id`;
- `relation_key`;
- `source_record_id`;
- `target_record_id`;
- constraints que comprovem o mesmo tenant;
- cardinalidade validada no write path.

## `runtime_field_index`

- `tenant_id`, `application_id`, `object_type_key`, `field_key`, `record_id`;
- colunas tipadas mutuamente exclusivas: text, numeric, date, boolean, UUID;
- reconstruível a partir de `runtime_record.data` e SchemaRelease;
- nunca tratado como fonte de verdade.

## Estratégias rejeitadas no spike

- EAV como fonte de verdade;
- DDL síncrono por clique;
- paths/casts livres enviados pelo cliente;
- relação armazenada apenas como UUID solto dentro do JSONB.
