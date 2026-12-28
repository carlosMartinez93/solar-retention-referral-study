# Weekend plan (2 h blocks)

Escopo do fim de semana: dados + notebooks 01–04 + README. Segmentação (05) e dashboard ficam para a semana 2.
Regra de corte: se um bloco estourar 30 min, o item de menor prioridade da lista sai, não o seu sono.

## Sábado
| Bloco | Entrega | Pronto quando |
|---|---|---|
| S1 09–11 | Repo, venv, `data_download`, `data_adapt`, teste de contrato | `pytest -q` verde, `customers.parquet` com 7.043 linhas |
| S2 11–13 | NB01 parte 1: EDA de churn + regressão logística baseline | AUC no teste, coeficientes como odds ratio |
| S3 14–16 | NB01 parte 2: Random Forest, matriz de confusão, lift por decil, importância por permutação | Tabela "top 20% de risco captura X% dos churners" |
| S4 16–18 | `simulate.py`: painel mensal + indicações com efeito A/B plantado + fraude | Testes de contrato das tabelas simuladas verdes |

## Domingo
| Bloco | Entrega | Pronto quando |
|---|---|---|
| D1 09–11 | NB02 A/B: tamanho de amostra, teste z de proporções, IC, custo por cliente adquirido | Recomendação A ou B com custo, e simulação de poder (o teste recupera o efeito em ~80% das réplicas?) |
| D2 11–13 | NB03 coorte: matriz de retenção + heatmap + leitura de negócio | Heatmap salvo em `reports/figures` |
| D3 14–16 | NB04 indicação: conversão, CAC, valor indicado vs. não indicado, regras de fraude | Tabela de casos marcados e taxa de falso positivo contra o rótulo simulado |
| D4 16–18 | README PT/EN, limitações, `make all` num venv limpo, primeiro push | Clone limpo roda do zero |

## Semana 2 (fora do fim de semana)
- NB05 segmentação (RFM adaptado por regras primeiro; k-means só se agregar)
- Dashboard Streamlit com os KPIs dos notebooks
- 5 perguntas de entrevista + 3 bullets de CV
