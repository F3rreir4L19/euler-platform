# Assumption Register — Fase 0

Status global: **aceito provisoriamente para execução**, aguardando validação de Produto, Arquitetura, Segurança e Gestão.

As hipóteses não são fatos de mercado. Elas impedem paralisia e possuem gatilhos explícitos de revisão.

| ID | Hipótese de trabalho | Confiança / dono | Validação | Revisar quando |
|---|---|---|---|---|
| AS-01 | Operações internas B2B no Brasil, sujeitas à LGPD; não iniciar por saúde, fiscal, bancário ou outro domínio altamente regulado. | Baixa / Produto | Entrevistas com 8–12 organizações e análise de 3 fluxos reais. | O primeiro cliente exigir controles regulatórios específicos. |
| AS-02 | Envelope inicial: até 50 tenants e 10 milhões de records; benchmark da Fase 0 com 1 milhão em dois tenants. | Baixa / Produto + Arquitetura | Forecast comercial e modelagem de carga antes da Fase 1. | Volume projetado superar 10× ou exigir residência dedicada. |
| AS-03 | SaaS compartilhado inicialmente; self-hosted e white-label fora do compromisso do MVP. | Média / Produto | Entrevistas comerciais e restrições contratuais. | O canal comercial depender de self-hosted ou white-label. |
| AS-04 | Sem banco dedicado, BYOK ou restore individual garantido no MVP; TenantDataLocator preserva rota futura. | Média / Produto + Compliance | Questionários de segurança de prospects. | Contrato exigir database dedicado, BYOK ou restore individual. |
| AS-05 | Portais para clientes externos ficam fora da primeira entrega comercial. | Baixa / Produto | Validação das jornadas prioritárias. | Uma aplicação de referência depender de usuários externos. |
| AS-06 | Solicitações internas, CRM comercial e gestão de contratos testam a generalidade. | Alta / Produto + Arquitetura | Modelagem comparativa e walkthrough com usuários. | Os casos não cobrirem relações, estados e autorização suficientes. |
| AS-07 | Owner, equipe, papel e aplicação bastam inicialmente; compartilhamento ad hoc por record é adiado. | Média / Produto + Segurança | Matriz de permissões dos casos de referência. | Clientes exigirem compartilhamento individual ou recursivo. |
| AS-08 | Estado único, tarefas humanas e timers simples; sem paralelismo obrigatório e sem migração universal. | Média / Produto + Arquitetura | Mapear duração e paralelismo dos três casos. | Processos durarem meses com paralelismo e compensações. |
| AS-09 | Tokens, componentes oficiais e layouts responsivos; sem HTML/CSS/JS livre. | Alta / Produto + UX | Protótipo do renderer e teste com usuários não técnicos. | Casos prioritários não forem representáveis sem escape livre. |
| AS-10 | Código Python/JS de tenant não é requisito confirmado; webhooks e ações registradas cobrem o início. | Alta / Produto + Segurança | Entrevistas e análise de extensões reais. | Demanda paga e recorrente justificar runner isolado. |
| AS-11 | A arquitetura acomoda realtime e batch; a Fase 0 define contratos e não implementa integration hub. | Média / Produto + Arquitetura | Inventário das cinco integrações prioritárias. | Integração crítica alterar o modelo transacional ou identidade. |
| AS-12 | Equipe pequena, serviços gerenciados e sem Kubernetes/Kafka; orçamento exato permanece bloqueado. | Média / Gestão | Confirmar equipe, cloud e orçamento antes da Fase 1. | Equipe, financiamento ou requisito on-premises mudar. |

## Decisão de M0

- Hipóteses adotadas em: 24 de julho de 2026.
- Natureza: provisória.
- Próxima revisão obrigatória: antes do primeiro commit da Fase 1.
- Mudanças de alto impacto devem gerar atualização deste registro e referência em ADR.
