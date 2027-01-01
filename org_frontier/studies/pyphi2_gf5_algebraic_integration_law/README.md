# Finite-Field GF(5) Extension of the Algebraic Integration Theorem

Extends the exact `GF(2)` and `GF(3)` image-membership law (`phi_s(s) > 0 <=> s in im(M)`) to `GF(5)` using PR #187's native 5-state non-binary `FactoredTPM` engine (`IIT_4_0_2026`): 10 strongly connected `3 x 3` matrices mod 5 evaluated exhaustively over all `5^3 = 125` states each (`1,250` states) plus 2 strongly connected `4 x 4` matrices mod 5 (`64` deterministic spread states each, `128` states; total `1,378` states).

## Key Results

- **Total states evaluated:** `1378` across `12` matrices over `GF(5)`.
- **Zero false positives (exact necessity):** `fp = 0`, `tn = 544`, **precision = `1`** — 100.0% of states outside `im(M)` yield exact `phi_s = 0.000000`.
- **Overall accuracy:** **`98.26%`** (`tp = 810`, `fn = 24`, recall = `0.971223`).

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_gf5_algebraic_integration_law/study.py
```
