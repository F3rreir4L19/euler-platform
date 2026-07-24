# Contrato mínimo do TenantContext

| Campo | Obrigatório | Origem | Uso |
|---|---|---|---|
| `tenant_id` | Sim | Membership ativo e seleção explícita | RLS, cache, audit e ownership. |
| `principal_id` | Sim | Identidade autenticada | Autorização e auditoria. |
| `membership_id` | Sim para usuário | Vínculo verificado | Escopos e revogação. |
| `application_id` | Quando aplicável | Rota/command validado | Escopo da aplicação. |
| `actor_type` | Sim | `user`, `service`, `support` | Políticas e auditoria. |
| `request_id` / `trace_id` | Sim | Edge/observabilidade | Correlação. |
| `policy_version` | Quando existir decisão | PDP | Reprodutibilidade. |
| `issued_at` / `expires_at` | Envelope assíncrono | Emissor confiável | Rejeitar contexto antigo/adulterado. |

## Ciclo de vida

1. autenticar principal;
2. resolver membership válido;
3. selecionar tenant explicitamente;
4. construir contexto imutável;
5. iniciar transação;
6. aplicar `SET LOCAL app.tenant_id`;
7. executar application service;
8. encerrar transação;
9. verificar que a conexão volta limpa ao pool.

## Proibições

- confiar em `tenant_id` isolado de header, URL ou payload;
- aplicar `SET` persistente na sessão;
- usar role owner/BYPASSRLS no runtime;
- executar worker sem envelope verificado;
- criar “superusuário global” que navega tenants por padrão.
