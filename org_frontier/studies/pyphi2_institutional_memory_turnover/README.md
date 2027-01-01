# Institutional Memory and Staff Turnover / Churn Collapse (n = 6, 16, 20)

Models a Mobius organization where leadership (`[0, 1]` at `n = 6`; `[0..3]` at `n = 16, 20`) retains zero churn while staff reset to 50/50 random noise with probability `p_churn in {0.0, 0.10, 0.25, 0.50, 0.75, 1.0}` under both `conformist_ising` and `deliberative_mobius` dynamics (`IIT_4_0_2023`, `IIT_4_0_2026`, `macro.complexes()`, `actual.account()`, and `n = 16, 20` `UPPER_BOUND`).

## Key Results

1. **Conformist Ising loses whole-system maximal-complex status earlier (`p_churn = 0.75`)** — collapsing `maximal_complex()` onto leadership `[0, 1]` while `phi_s = 0.015582` — and yields `phi_s = 0.000000` at `d = 1` across every churn rate.
2. **Deliberative Mobius sustains a unified 6-unit complex through `p_churn = 0.75`** (`phi_s = 0.110449`, 7.1x higher than Ising, identical at `d = 0` and `d = 1`), collapsing onto leadership `[0, 1]` only at complete 100% amnesia (`p_churn = 1.0`).
3. **Large-`n` `UPPER_BOUND` (`n = 16, 20`, 10/10 certified):** Smooth decay down to `2.1e-05` at `p_churn = 0.75` (`n = 20`) and exact `0.000000` at `p_churn = 1.0`.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_institutional_memory_turnover/study.py
```
