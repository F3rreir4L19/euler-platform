# Aplicação de referência B — CRM comercial

Papel: **pressionar relações, filtros e volume**.

## Objetos

- Conta
- Contato
- Oportunidade
- Atividade

## Campos representativos

Valor, etapa, probabilidade, owner e data prevista.

## Pressões arquiteturais

- relações 1:N e N:N;
- filtros por equipe;
- decimal canônico;
- ordenação estável;
- paginação por cursor;
- agregações futuras e decisão sobre read models.

Não será implementado integralmente na Fase 0. Seus payloads entram no dataset sintético e na revisão dos ADRs.
