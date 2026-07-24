# ADR-001 — Monólito modular orientado a eventos

- **Status:** Proposed
- **Data:** 2026-07-24
- **Owners:** Arquitetura; revisar com Segurança/Produto quando aplicável
- **Evidências:** ainda não coletadas
- **Dependências:** Nenhuma dependência formal registrada.

## Pergunta

Qual estilo inicial reduz complexidade operacional sem sacrificar fronteiras, testabilidade e extração futura?

## Contexto

Equipe pequena, domínio amplo, necessidade de mudanças atômicas entre metadata, records e runtime, e ausência de evidência para microsserviços.

## Opções consideradas

- Monólito tradicional com camadas genéricas.
- Monólito modular com bounded contexts, ownership e outbox.
- Microsserviços por contexto desde o início.

## Decisão proposta

Adotar monólito modular com um deploy lógico, transações locais e eventos/outbox para efeitos assíncronos. Fronteiras são pacotes, APIs públicas, ownership de tabelas e testes de importação.

## Consequências esperadas

As consequências abaixo são uma elaboração operacional provisória da decisão e devem ser revisadas após o experimento.

### Positivas

- Operação inicial menor.
- Transações locais entre mudanças coerentes.
- Extração futura baseada em evidência.

### Negativas / custos

- Disciplina arquitetural precisa ser automatizada.
- Banco compartilhado pode virar integração clandestina.
- Deploy lógico continua acoplando janela de release.

## Riscos a atacar

- RSK-09 escopo construir tudo.
- RSK-11 lock-in.
- RSK-12 monólito desorganizado.
- RSK-13 custo operacional.

## Experimento de validação

Criar o walking skeleton com contextos mínimos de identity/tenancy, metadata/publishing e records. Introduzir deliberadamente dependência proibida e garantir que o teste de arquitetura falhe.

## Evidência a coletar

Grafo de imports; ownership de models/migrations; tempo de build/test; chamadas cruzadas; necessidade real de transações entre contextos.

## Critérios de aceite

- [ ] Nenhum contexto importa internals de outro.
- [ ] Nenhum contexto consulta tabela de outro como API.
- [ ] Commands e queries atravessam interfaces públicas.
- [ ] Outbox é persistida na mesma transação do fato.

## Condição de revisão

Quando um contexto apresentar dois ou mais sinais: escala/SLO incompatível, equipe independente, blast radius, runtime diferente, deploy independente ou limite de banco.

## Resultado

Preencher após o experimento:

- decisão: `Accepted | Rejected | Superseded | Proposed — blocked`;
- links de evidência;
- limites confirmados;
- consequências observadas;
- backlog obrigatório.
