# Matriz de consultas do benchmark

| ID | Consulta | Resultado esperado |
|---|---|---|
| Q-01 | Lookup por record_id + tenant | Índice seletivo e zero acesso ao outro tenant. |
| Q-02 | `status = open` | Índice apropriado e paginação estável. |
| Q-03 | `due_date` entre datas | Range tipado, sem cast por linha. |
| Q-04 | `amount >= valor` + sort desc | Projeção tipada e desempate por id. |
| Q-05 | Três filtros + owner/team | Plano previsível e dentro do budget. |
| Q-06 | Relação category/department | Um hop controlado e sem N+1. |
| Q-07 | Count por status | Baseline para decidir read model. |
| Q-08 | Cursor em página profunda | Latência estável; sem offset profundo. |
| Q-09 | Sort em campo não sortable | Rejeição antes do SQL. |
| Q-10 | Filtro em campo não autorizado | Rejeição sem revelar existência/valor. |
