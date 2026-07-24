# Linguagem ubíqua mínima

| Termo | Significado na Fase 0 |
|---|---|
| Tenant | Fronteira explícita de isolamento e administração. |
| Membership | Vínculo verificado de um principal com um Tenant. |
| Application | Sistema de negócio instalado/criado dentro de um Tenant. |
| Workspace | Área mutável de autoria, com revision/ETag. |
| ObjectType | Tipo semântico configurável de Record. |
| FieldSpec | Contrato de tipo, validação e capability de consulta de um campo. |
| SchemaRelease | Snapshot imutável e validado do schema. |
| ReleaseBundle | Conjunto imutável de artefatos compilados e compatíveis. |
| Publication | Ato auditado de ativar um ReleaseBundle. |
| Record | Instância de ObjectType validada contra um SchemaRelease. |
| RecordLink | Relação materializada entre Records do mesmo Tenant. |
| FieldIndex | Projeção tipada, seletiva e reconstruível para consulta. |
| TenantContext | Contexto autenticado e verificável usado em request, SQL, worker e audit. |
| Query AST | Linguagem tipada e limitada de consulta. |
| FieldMask | Campos que podem aparecer em seleção e resposta. |
| QueryScope | Restrições de records/campos aplicadas antes da compilação SQL. |
