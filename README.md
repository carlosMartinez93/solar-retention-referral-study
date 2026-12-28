# Solar subscription: churn propensity, referral A/B test and cohort retention
*Applied study / personal project — not production work.*

🇧🇷 [Português](#português) · 🇬🇧 [English](#english)

---

## Português

> **Estudo aplicado.** Projeto pessoal para praticar métodos de Inteligência de Mercado. Nenhum dado é de empresa real; parte dos dados é **simulada** (ver *Proveniência dos dados*).

### Problema
Uma empresa de geração distribuída vende energia solar por assinatura (desconto na conta de luz) e tem um programa de indicação em que quem indica e quem é indicado ganham desconto. Perguntas:
1. Quais clientes têm maior risco de cancelar, e quem deve receber incentivo de retenção?
2. Vale a pena pagar R$ 50 em vez de R$ 30 por indicação?
3. Como a retenção evolui por coorte de entrada?
4. Clientes indicados valem mais que os não indicados? Há fraude de autoindicação?

### Proveniência dos dados
| Tabela | Origem | Real ou simulado |
|---|---|---|
| `customers` | IBM Telco Customer Churn (7.043 clientes), colunas renomeadas para o contexto de energia | real (outro setor) |
| `customer_months` | gerado em `src/solar_study/simulate.py` | **simulado** |
| `referrals` | gerado em `src/solar_study/simulate.py` | **simulado** |

Mapeamento de colunas: ver `COLUMN_MAP` em `src/solar_study/data_adapt.py`. Colunas sem analogia defensável (streaming, telefonia) foram descartadas.

### Abordagem
<!-- TODO: 1 parágrafo por notebook, com o método e o porquê -->

### Resultados
<!-- TODO: 3–5 números-chave. Nos notebooks simulados, reporte se o método RECUPEROU o efeito plantado, não "descobertas". -->

### Limitações
- O Telco é um snapshot: `tenure` e churn no último mês. Não há datas de entrada nem histórico mensal, então a coorte usa um painel **simulado**.
- O efeito do teste A/B foi **plantado** na simulação; o notebook demonstra desenho, poder e decisão, não um resultado de negócio.
- Dados de telecom (EUA) usados como proxy de energia por assinatura no Brasil.
<!-- TODO: completar -->

### O que eu faria com dados reais
<!-- TODO: event log de faturamento, survival analysis, holdout de campanha de retenção, uplift model -->

### Como reproduzir
```bash
make setup && source .venv/bin/activate
make all
```

---

## English

> **Applied study.** Personal project to practise market-intelligence methods. No real company data; part of the data is **simulated** (see *Data provenance*).

<!-- TODO: mirror the Portuguese sections: Problem, Data provenance, Approach, Results, Limitations, With real data, Reproduce -->
