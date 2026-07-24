# ADR-005 — Workspace mutável e ReleaseBundle imutável

- **Status:** Proposed
- **Data:** 2026-07-24
- **Owners:** Arquitetura; revisar com Segurança/Produto quando aplicável
- **Evidências:** ainda não coletadas
- **Dependências:** ADR-004.

## Pergunta

Como permitir experimentação e rollback sem o runtime depender de definições em edição?

## Contexto

Metadados dirigem validação, UI, query e execução. Publicar peças separadas ou ler workspaces mutáveis em produção cria drift, estados impossíveis e bugs irreproduzíveis.

## Opções consideradas

- Runtime lê tabelas de edição.
- Versionar cada artefato independentemente sem bundle.
- Workspace mutável; releases compilados; ReleaseBundle imutável ativado por Publication.

## Decisão proposta

Autoria ocorre em workspaces com revisão otimista. Publicação captura snapshot consistente, calcula diff e fingerprint, compila artefatos e cria ReleaseBundle imutável. Publication ativa o bundle por ponteiro transacional.

## Consequências esperadas

As consequências abaixo são uma elaboração operacional provisória da decisão e devem ser revisadas após o experimento.

### Positivas

- Runtime determinístico e cacheável.
- Diff e rollback lógico auditáveis.
- Falha parcial não produz versão híbrida.

### Negativas / custos

- Compilação e compatibilidade exigem tooling.
- Rollback de metadados não desfaz perda de dados.
- Bundles precisam política de retenção.

## Riscos a atacar

- RSK-03 metadata/data.
- RSK-06 schema visual.
- RSK-15 migrations.
- RSK-16 cache/release.

## Experimento de validação

SPK-003 publica v1, cria records, edita v2, simula falha, ativa v2 e executa rollback lógico para v1 sem alterar o bundle anterior.

## Evidência a coletar

Hashes, diff semântico, atomicidade, comportamento de cache, leitura de records antigos e falhas injetadas.

## Critérios de aceite

- [ ] Runtime nunca lê workspace.
- [ ] Bundle publicado não sofre UPDATE.
- [ ] Ativação é atômica e auditada.
- [ ] Rollback declara que não restaura dados purgados.

## Condição de revisão

Se o bundle se tornar objeto onipresente ou se publicação exigir coordenação distribuída real.

## Resultado

Preencher após o experimento:

- decisão: `Accepted | Rejected | Superseded | Proposed — blocked`;
- links de evidência;
- limites confirmados;
- consequências observadas;
- backlog obrigatório.
