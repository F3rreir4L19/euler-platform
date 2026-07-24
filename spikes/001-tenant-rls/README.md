
# SPK-001 — TenantContext, RLS e pooling

## Objetivo

Tentar falsificar a hipótese de que tabelas compartilhadas com PostgreSQL RLS, role de runtime não proprietária e `SET LOCAL` transacional impedem acesso cross-tenant mesmo quando a camada de aplicação esquece filtros.

## Estado

`implementation-ready / execution-pending`

O código, as roles, as policies e as suítes TST-001–004 estão preparados. A evidência só existe depois da execução contra PostgreSQL real; arquivos presentes não significam ADR aceito.

## Componentes mínimos

- Django 5.2 e Psycopg 3;
- PostgreSQL 17 em Docker Compose;
- `Tenant`, `Membership`, `Application` e `RuntimeRecord`;
- roles separadas `phase0_owner` e `phase0_runtime`;
- `ENABLE` + `FORCE ROW LEVEL SECURITY`;
- policies separadas para `SELECT`, `INSERT`, `UPDATE` e `DELETE`;
- `TenantContext` imutável;
- resolução de membership por função `SECURITY DEFINER` com privilégios mínimos;
- envelope HMAC para worker, com expiração e revalidação da membership;
- testes HTTP, SQL direto, pooling A/B/A e worker.

## Execução reproduzível

Pré-requisito: Docker com Compose.

```bash
cd spikes/001-tenant-rls
make static
make test
# para capturar evidências sanitizadas após a suíte passar:
make evidence
```

O comando de integração cria um PostgreSQL descartável, executa migrations como `phase0_owner` e roda a suíte como `phase0_runtime`.

Para inspeção manual:

```bash
make up
curl -H 'Authorization: Bearer token-a' \
     -H 'X-Tenant-Slug: tenant-a' \
     http://localhost:8001/api/records
```

Reset completo:

```bash
make reset
```

## Limite de confiança essencial

RLS baseada em `app.tenant_id` protege contra filtros esquecidos e queries raw executadas **dentro de um TenantContext já validado**. Ela não transforma a credencial `phase0_runtime` em uma fronteira segura contra comprometimento total: uma SQL injection capaz de executar `set_config()` ou um atacante com a senha do banco pode escolher outro valor. Prevenção de injeção, proteção das credenciais e redução do blast radius continuam obrigatórias.

## Fronteiras deliberadas

- tokens fixos são apenas um autenticador de laboratório;
- `identity_tenant` e `identity_membership` são control-plane; runtime não possui `SELECT` direto;
- não há engine de autorização, dados dinâmicos completos ou infraestrutura de produção;
- o superusuário PostgreSQL existe apenas no harness para seed e ataques controlados;
- este diretório expira e não será copiado automaticamente para a Fase 1.

## Kill criteria

- qualquer leitura ou escrita cross-tenant;
- role runtime proprietária, superuser ou `BYPASSRLS`;
- contexto residual após devolver conexão ao pool;
- worker depender de middleware HTTP;
- request conseguir escolher tenant sem membership ativa.
