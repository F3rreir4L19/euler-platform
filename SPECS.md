# Euler Platform — Especificações

## Propósito

Estudar como seria uma plataforma empresarial configurável, multi-tenant,
metadata-driven e extensível, capaz de hospedar diferentes aplicações de
negócio — no espírito do Odoo e do ERPNext/Frappe — desenhada a partir dos
princípios de aplicações data-intensive.

Este arquivo é um índice. Ele não substitui os ADRs nem os documentos
arquiteturais detalhados.

## Fontes canônicas

- Arquitetura congelada:
  - `docs/source/architecture-v0.1.docx`
- Architecture Decision Pack:
  - `docs/source/architecture-decision-pack-v0.1.docx`
- ADRs:
  - `docs/adr/`
- Contratos:
  - `docs/contracts/`
- Modelo relacional:
  - `docs/data/minimal-relational-model.md`
- Threat model:
  - `docs/threat-model/phase-0-dfd.md`
- Matriz de riscos:
  - `docs/risks/traceability-matrix.md`
- Catálogo de testes:
  - `docs/tests/test-catalog.md`

## Arquitetura proposta

- monólito modular;
- bounded contexts;
- portas e adaptadores;
- vertical slices;
- eventos de domínio;
- outbox para propagação assíncrona;
- PostgreSQL como sistema de registro;
- tabelas compartilhadas com `tenant_id` e RLS;
- armazenamento híbrido para registros configuráveis;
- editor e runtime React separados;
- releases publicados imutáveis;
- REST/OpenAPI e Query AST restrita;
- execução de código não confiável fora do MVP.

## Invariantes

- zero acesso cross-tenant;
- nenhuma relação entre tenants diferentes;
- runtime não executa workspace em edição;
- release publicado é imutável;
- record referencia sua versão de schema;
- autorização é aplicada em HTTP, workers, exports e administração;
- consumidores assíncronos são idempotentes;
- segredos nunca entram em metadados ou auditoria;
- scripts de tenant não executam no processo Django.

## Aplicações de referência

As decisões devem ser verificadas contra:

1. solicitações internas;
2. CRM comercial;
3. gestão de contratos.

## Escopo atual

A Fase 0 valida:

- RLS e pooling;
- armazenamento híbrido;
- publicação por ReleaseBundle;
- renderer React baseado em schema;
- walking skeleton;
- benchmark com um milhão de registros.

A Fase 0 não constrói produto comercial.
