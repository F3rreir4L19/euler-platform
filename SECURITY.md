# Segurança — Fase 0

Este repositório utiliza apenas dados sintéticos.

## Não permitido

- dados reais de clientes;
- credenciais reais;
- tokens, cookies ou secrets válidos;
- dumps de produção;
- endpoints externos de produção;
- execução de código não confiável.

## Incidentes durante spikes

Qualquer acesso cross-tenant, bypass de RLS, contexto residual ou exposição de payload sensível é **kill criterion**. Interrompa o experimento, preserve a evidência e marque o ADR correspondente como `Rejected` ou `Proposed — blocked` até nova decisão.

## Relato

Registre a descoberta em `docs/phase-0/final-report.md` ou em um relatório do spike, removendo dados sensíveis. Não publique prova de conceito explorável fora do repositório controlado.
