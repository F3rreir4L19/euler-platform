# Contribuição na Fase 0

## Princípio

Cada alteração deve declarar qual hipótese tenta validar ou falsificar. A quantidade de código não é métrica de progresso.

## Fluxo

1. Escolha um ADR, risco ou teste rastreável.
2. Crie uma mudança pequena e reproduzível.
3. Registre comandos, ambiente e resultados.
4. Atualize o relatório do spike.
5. Atualize a matriz de rastreabilidade.
6. Só altere o status de um ADR após revisão da evidência.

## Commits

Use o plano em `docs/phase-0/commit-plan.md`. Não misture uma grande mudança experimental com a decisão documental que ela pretende testar.

## Regras arquiteturais

- Contexto A conhece apenas a interface pública de B.
- Models e tabelas possuem dono único.
- Acesso ORM cruzado é proibido.
- Sinais globais do Django não funcionam como barramento de domínio.
- `shared/utils.py` não é permitido como depósito genérico.
- Nenhuma camada pode contornar TenantContext, RLS ou autorização.

## Evidência mínima de spike

- hipótese;
- condição de falsificação;
- ambiente reproduzível;
- comandos;
- dataset;
- resultados positivos e negativos;
- planos SQL ou traces quando aplicável;
- limitações;
- recomendação para o ADR;
- data de expiração.
