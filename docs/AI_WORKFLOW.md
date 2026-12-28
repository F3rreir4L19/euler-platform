# Workflow de desenvolvimento com IA

## Papéis

### Humano

- define prioridades;
- aprova mudanças de escopo;
- aprova ações privilegiadas;
- revisa diffs e decisões;
- aceita ou rejeita ADRs.

### ChatGPT arquiteto

- produz especificações;
- interpreta resultados;
- revisa decisões;
- prepara prompts e critérios;
- impede avanço sobre hipóteses não validadas.

### Codex CLI

- inspeciona o repositório;
- executa tarefas locais;
- modifica apenas o escopo autorizado;
- roda testes;
- captura evidências;
- produz relatório técnico.

## Ciclo de uma tarefa

1. criar especificação em `docs/task-plans/`;
2. abrir branch específica;
3. iniciar sessão nova do Codex;
4. pedir reconhecimento sem alterações;
5. aprovar o plano;
6. executar;
7. revisar testes e diff;
8. criar relatório em `docs/task-reports/`;
9. solicitar revisão do Codex;
10. revisão humana;
11. commit pequeno;
12. atualizar roadmap e estado quando aplicável.

## Princípios

- uma tarefa por sessão;
- contexto explícito;
- commits pequenos;
- testes próximos à mudança;
- falha registrada antes da correção;
- refatoração contínua;
- nenhuma evidência inventada;
- nenhum documento atualizado para esconder resultado ruim.

## Handoff obrigatório

Ao terminar, o relatório deve conter:

- objetivo;
- arquivos alterados;
- comandos executados;
- resultados;
- falhas;
- riscos;
- decisões sugeridas;
- próximos passos;
- hash do commit, quando existir.
