# Work plan (2-hour blocks)

Scope: data + notebooks 01–04 + README. Segmentation (05) and the dashboard move to phase 2.
Cut rule: if a block overruns by 30 minutes, the lowest-priority item on the list is dropped.

## Day 1
| Block | Deliverable | Done when |
|---|---|---|
| S1 | Repo, venv, `data_download`, `data_adapt`, data contract test | `pytest -q` passes, `customers.parquet` has 7,043 rows |
| S2 | NB01 part 1: churn EDA + logistic regression baseline | Test-set AUC, coefficients as odds ratios |
| S3 | NB01 part 2: Random Forest, confusion matrix, lift by decile, permutation importance | Table "top 20% risk captures X% of churners" |
| S4 | `simulate.py`: monthly panel + referrals with planted A/B effect + fraud | Data contract tests for simulated tables pass |

## Day 2
| Block | Deliverable | Done when |
|---|---|---|
| D1 | NB02 A/B: sample size, two-proportion z-test, CI, cost per acquired customer | A-or-B recommendation with cost, and a power simulation (does the test recover the effect in ~80% of replicates?) |
| D2 | NB03 cohort: retention matrix + heatmap + business reading | Heatmap saved to `reports/figures` |
| D3 | NB04 referral: conversion, CAC, referred vs. non-referred value, fraud rules | Table of flagged cases and false-positive rate against the simulated label |
| D4 | README, limitations, full run in a clean venv | A fresh clone runs end to end |

## Phase 2
- NB05 segmentation (rule-based adapted RFM first; k-means only if it adds something)
- Streamlit dashboard with the notebooks' KPIs
- Interview questions + CV bullets
