# Exact Image-Membership Theorem (GF(2), GF(3), and Nonlinear Perturbation)

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81` (`EXACT` MIP search, `IIT_4_0_2023` & `IIT_4_0_2026`).

## Main Results
1. **H1 — Binary `GF(2)` exhaustive test (24 strongly connected singular graphs, `n = 4, 5, 6`, 896 graph-states x 2 `eps` x 2 formalisms = 3,584 evaluations):**
   - Exact confusion matrix of `(phi_s(s) > 0)` vs `(s in im(M))`: **`TP = 412, FP = 0, TN = 484, FN = 0` (100.0000% exactness, 0 exceptions)** across every regime (`IIT_4_0_2023` and `IIT_4_0_2026`, `eps = 0.05` and `eps = 0.15`).
   - Naive `M s != 0` achieves only `43.75%` accuracy.
   - **Cause-vs-effect mechanism:** States inside `im(M)` have positive cause and effect (`c = 0.717, e = 1.273` at `eps = 0.05`; `c = 0.427, e = 0.579` at `eps = 0.15`). States outside `im(M)` have **`cause = 0.000`** while effect stays strongly positive (`e = 2.412` at `eps = 0.05`, `e = 0.829` at `eps = 0.15`).
2. **H2 — Ternary `GF(3)` exhaustive test (12 strongly connected singular graphs, `n = 4`, 81 states each = 972 evaluations):**
   - Confusion matrix: **`TP = 288, FP = 0, TN = 666, FN = 18` (`98.15%` accuracy, `0` false positives)**.
   - Same cause-collapse mechanism: inside `im(M)` `c = 0.645, e = 1.265`; outside `im(M)` `c = 0.000, e = 1.353`.
3. **H3 — Nonlinear `AND`/`OR` perturbation on singular `n = 6` ring (`nullity = 2`, 16 states in `im(M)`, 48 outside):**
   - Across all `alpha in {0.0, 0.1, 0.25, 0.5, 1.0}` on 1 unit (`[0]`) or 2 units (`[0, 1]`), **`0 / 48`** states outside `im(M)` are lifted to `phi_s > 0`.
   - Strong monotone nonlinearity erodes positive states inside `im(M)` (dropping from `16/16` to `8/16` on 1 unit and `4/16` on 2 units at `alpha = 1.0`).

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
