# Threat model e DFD — Fase 0

## DFD provisório

```mermaid
flowchart LR
    U[Usuário / atacante] -->|HTTP + IDs + Query AST| EDGE[Edge / auth]
    EDGE -->|TenantContext imutável| API[Django application services]
    API -->|SET LOCAL + SQL parametrizado| DB[(PostgreSQL + RLS)]
    API -->|Publication command| PUB[Metadata compiler]
    PUB --> DB
    API -->|Envelope assinado| W[Worker mínimo]
    W -->|TenantContext reconstruído| DB
    DB -->|records/releases| API
    API -->|response com FieldMask| U
```

## Trust boundaries

1. entrada HTTP não confiável;
2. contexto autenticado dentro do processo;
3. conexão PostgreSQL sob role de runtime;
4. envelope assíncrono;
5. metadado mutável versus release publicado.

## Ameaças e controles a provar

| Ameaça | Entrada | Controle |
|---|---|---|
| Cross-tenant / IDOR | record/application/relation ID de outro tenant | TenantContext, RLS, QueryScope, testes A/B. |
| Tenant spoofing | header, URL ou payload | tenant resolvido por membership e contexto imutável. |
| SQL/query injection | field path, operador, sort ou cast | AST tipada, allowlist e parâmetros. |
| Query DoS | nesting, sort sem índice, página profunda | budget, capabilities, cursor e timeout. |
| Metadata tampering | bundle parcial/alterado | imutabilidade, hash e ativação transacional. |
| Privilege bypass | frontend oculta; backend filtra/ordena | FieldMask/QueryScope antes do SQL. |
| Context residue | conexão A reutilizada por B | `SET LOCAL`, transação e teste A/B/A. |
| TOCTOU | autorização/release muda durante write | versões, transação e concorrência otimista. |
| Sensitive logging | payload/PII em erro ou trace | schemas de log, redaction e correlação. |
| Boundary erosion | ORM/tabela de outro contexto | testes de arquitetura e ownership. |

## Limite da barreira RLS por GUC

O SPK-001 valida falhas de aplicação sob um `TenantContext` autenticado. A role de runtime consegue definir custom GUCs e, portanto, RLS por `current_setting()` não resiste sozinha a SQL injection arbitrária ou roubo da credencial do banco. Esses cenários pertencem à trust boundary do processo runtime e exigem queries parametrizadas/AST restrita, segredo protegido, role de menor privilégio e detecção operacional.

## Kill criteria do SPK-001

Qualquer leitura ou escrita cross-tenant, dependência de middleware HTTP para jobs, role privilegiada no runtime ou contexto residual encerra o spike e bloqueia ADR-003.
