
# Relatório — SPK-001 — TenantContext, RLS e pooling

## Estado

`execution-pending`

A implementação e a suíte foram preparadas em 24 de julho de 2026. Este ambiente de geração não possui Docker nem servidor PostgreSQL, portanto nenhuma conclusão empírica foi registrada ainda.

## Ambiente alvo

- Python 3.13;
- Django 5.2;
- Psycopg 3;
- PostgreSQL 17;
- Docker Compose;
- role de migration `phase0_owner`;
- role de runtime `phase0_runtime`.

## Comandos reproduzíveis

```bash
cd spikes/001-tenant-rls
make static
make test
```

## Dataset / seeds

Dois tenants sintéticos, uma membership e uma application por tenant, um record por tenant. UUIDs são determinísticos e não contêm dados reais.

## Resultados

Pendente de execução em host com Docker/PostgreSQL.

## Cenários que tentam quebrar a hipótese

- HTTP A→B e tenant spoofing;
- SQL direto sem filtro de aplicação;
- `WITH CHECK` em insert/update;
- acesso direto às tabelas de identidade;
- conexão física reutilizada A/B/A;
- envelope de worker adulterado, expirado e com membership revogada;
- inspeção de ownership, flags da role e `FORCE RLS`.

## Limite de confiança essencial

RLS baseada em `app.tenant_id` protege contra filtros esquecidos e queries raw executadas **dentro de um TenantContext já validado**. Ela não transforma a credencial `phase0_runtime` em uma fronteira segura contra comprometimento total: uma SQL injection capaz de executar `set_config()` ou um atacante com a senha do banco pode escolher outro valor. Prevenção de injeção, proteção das credenciais e redução do blast radius continuam obrigatórias.

## Falhas e limitações conhecidas antes da execução

- autenticador por tokens fixos é intencionalmente descartável;
- não testa PgBouncer em transaction pooling;
- não testa múltiplas databases Django;
- não mede latência de RLS;
- não cobre caminho administrativo auditado.

## Evidências

Pendente: saída do pytest, versão do PostgreSQL, `pg_policies`, `pg_roles`, PIDs do teste A/B/A e logs sanitizados.

## Recomendação ao ADR

`Proposed — blocked` até execução completa de TST-001–004.

## Data de descarte

30 dias após o primeiro commit de código do spike, salvo extensão explicitamente registrada.
