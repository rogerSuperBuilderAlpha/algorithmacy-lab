# Macro Coarse-Graining Emergence & Actual Causation Across the im(M) Boundary (n = 4, 6)

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81` (`pyphi.macro.complexes`, `pyphi.actual.account`).

## Main Results
1. **Part A — Macro Coarse-Graining & Causal Emergence (`n = 4, 6` → macro `n = 2, 3`):**
   - **Singular `GF(2)` noisy-XOR outside `im(M)` (`n = 4, 6`):** Micro `phi_s = 0.0000`, `macro_winner_phi = 0.0000`, `coarse_best = 0.0000` — macro coarse-graining cannot rescue preimage-less states outside `im(M)`.
   - **Ferromagnetic Ising (`n = 4, 6`, `beta = 1.0`):** At `n = 6, d = 1` dissent (micro whole `phi_s = 0.0000`), coarse-grained subsystem `[[1], [2, 3]]` achieves `0.1668 > 0` (excluding the dissenter). At `d = 0`, coarse-graining boosts `phi_s` from `0.2305 → 0.3761` (`n = 4`) and `0.1332 → 0.3761` (`n = 6`).
   - **One-way cooptation vs reciprocal governance (`n = 6`):** Under one-way cooptation (micro whole `0.0000`), macro coarse-graining consolidates only the top tier `[[0, 1, 2]]` (`0.4204`), never uniting both tiers. Under reciprocal governance (micro whole `0.1308`, micro mc `0.1556`), macro coarse-graining unifies both tiers into an emergent 2-macro-unit complex `[[0, 1, 2], [3, 4, 5]]` that wins global exclusion at **`0.3135`** (2.4x micro whole).
2. **Part B — Actual Causation (`pyphi.actual.account`, `n = 4`):**
   - **Across `im(M)` (`xor_n4`):** Even when whole-system `phi_s = 0.0000` outside `im(M)`, actual causation stays strongly nonzero on **8/8** states (`mean_cause_alpha = 2.6794`, `mean_effect_alpha = 2.6794`, `3.5` causes & `3.5` effects vs `2.7363 / 2.4880` inside `im(M)`).
   - **One-way cooptation vs reciprocal governance (`n = 4`):** One-way cooptation (`phi_s = 0.0000`) retains full token-level causal accountability (`15` causes + `15` effects, total `alpha = 15.8073`), while reciprocal governance (`phi_s = 0.2090`) increases total causal power to `20.7945` (+31.6%).

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
