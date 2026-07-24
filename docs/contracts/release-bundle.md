# Contrato mínimo do ReleaseBundle

## Conteúdo

| Bloco | Conteúdo |
|---|---|
| Identidade | `bundle_id`, `application_id`, `semantic_version`, `created_at`, `created_by`. |
| Compatibilidade | `bundle_schema_version`, `runtime_min_version`, `runtime_max_version` opcional. |
| Referências | `schema_release_id`, `experience_release_id` e placeholders ausentes de policy/workflow/automation. |
| Artefatos compilados | catálogo de campos, validator spec, query capabilities e form/list schema mínimo. |
| Integridade | fingerprints por artefato, `manifest_hash`; assinatura fica para promoção entre ambientes. |
| Governança | `source_workspace_revision`, diff summary, classificação de migration e refs de evidência. |

## Pipeline de publicação

1. capturar revisão consistente do Workspace;
2. validar keys, tipos, referências, capabilities e mudanças destrutivas;
3. calcular diff semântico;
4. classificar mudança: aditiva, compatível, condicional ou destrutiva;
5. compilar artefatos;
6. persistir SchemaRelease e ReleaseBundle imutáveis;
7. injetar falhas antes da ativação para testar atomicidade;
8. trocar `active_bundle_id` em transação;
9. registrar Publication e audit;
10. invalidar cache por `release_id`/`bundle_id`.

## Invariantes

- Workspace é mutável; ReleaseBundle é imutável.
- Runtime não consulta tabelas de autoria.
- Falha pré-ativação não muda o bundle ativo.
- Rollback reativa bundle anterior e não promete ressuscitar dados purgados.
