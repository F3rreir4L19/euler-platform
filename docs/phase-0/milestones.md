# Milestones e gates

| Marco | Conteúdo | Janela | Gate |
|---|---|---|---|
| M0 | Kickoff e premissas | 1–2 dias | AS-01–AS-12 registradas; casos aceitos. |
| M1 | ADRs e modelos iniciais | 3–4 dias | ADRs Proposed; C4/DFD e contratos revisados. |
| M2 | SPK-001 RLS/pooling | 3–5 dias | Matriz cross-tenant passa sob role runtime. |
| M3 | SPK-002 dados/query | 4–6 dias | Filtros, ordenação e relações com índice seletivo. |
| M4 | SPK-003 publicação | 3–4 dias | Bundle imutável, ativação atômica e rollback lógico. |
| M5 | SPK-004 renderer | 3–4 dias | Schema v1 renderiza e sobrevive a refatoração. |
| M6 | Walking skeleton | 3–5 dias | Fluxo vertical completo com dois tenants. |
| M7 | Benchmark e fechamento | 3–5 dias | Um milhão de records, abuse tests, ADRs decididos. |

M2–M5 só podem se sobrepor com pessoas diferentes. M6 não começa até cada spike produzir contrato provisório e lista de fragilidades.
