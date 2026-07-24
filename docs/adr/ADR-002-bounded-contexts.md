# ADR-002 — Bounded contexts e regras de dependência

- **Status:** Proposed
- **Data:** 2026-07-24
- **Owners:** Arquitetura; revisar com Segurança/Produto quando aplicável
- **Evidências:** ainda não coletadas
- **Dependências:** ADR-001.

## Pergunta

Quais fronteiras mínimas devem existir na Fase 0 e como impedir que o monólito se torne uma massa compartilhada?

## Contexto

A arquitetura completa possui treze contextos, mas instanciá-los todos durante um spike criaria cerimônia e pastas vazias. A Fase 0 precisa provar fronteiras sem construir o produto inteiro.

## Opções consideradas

- Uma aplicação Django única com módulos por camada.
- Todos os treze contextos completos desde o primeiro commit.
- Conjunto mínimo de contextos, com contratos e regras que possam expandir.

## Decisão proposta

Usar quatro contextos efetivos no spike: Identity & Tenant Governance; Metadata & Publishing; Dynamic Data Runtime; Experience Runtime. Authorization permanece como porta mínima integrada a tenancy. Audit é capacidade transversal com ownership explícito.

## Consequências esperadas

As consequências abaixo são uma elaboração operacional provisória da decisão e devem ser revisadas após o experimento.

### Positivas

- Ownership de dados explícito.
- Pacotes pequenos sem simular dezenas de serviços.
- Testes de arquitetura com regras objetivas.

### Negativas / custos

- Algumas fronteiras serão provisórias.
- Porta mínima de authorization pode precisar extração cedo.
- Excesso de abstração pode atrasar spikes.

## Riscos a atacar

- RSK-09 escopo.
- RSK-12 erosão de fronteiras.

## Experimento de validação

Mapear imports, tabelas e chamadas do walking skeleton. Bloquear acesso ORM cruzado, sinais globais e shared/utils.py. Revisar cada dependência pela regra “A conhece apenas a interface pública de B”.

## Evidência a coletar

Matriz de dependências; violações detectadas automaticamente; tamanho do kernel; ciclos; necessidade de acesso cruzado a dados.

## Critérios de aceite

- [ ] Grafo acíclico entre contextos.
- [ ] platform_kernel contém apenas IDs, TenantContext, eventos e observabilidade.
- [ ] Models têm dono único.
- [ ] Interfaces HTTP chamam application services, não ORM diretamente.

## Condição de revisão

Quando um contexto acumular responsabilidades incompatíveis ou quando uma fronteira gerar coordenação sem benefício mensurável.

## Resultado

Preencher após o experimento:

- decisão: `Accepted | Rejected | Superseded | Proposed — blocked`;
- links de evidência;
- limites confirmados;
- consequências observadas;
- backlog obrigatório.
