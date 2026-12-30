# GF(3) FN Diagnosis, Full Structure & Maximal Complex Inside/Outside im(M), and Multi-Step M^t

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81` (`EXACT` MIP search, `IIT_4_0_2026`).

## Main Results
1. **Part A — 18 `GF(3)` False Negatives Resolved (18 → 0):** All 18 FNs from Round 40 came from one single graph (`gid = 10`, `nullity = 1`) whose proportional columns `[1, 2]` over `GF(3)` created an exact symmetry tie (`NullCut`). Adding `0.002` probability jitter eliminated **18 / 18 FNs**, restoring **972 / 972 (100.00%)** exactness for `(phi_s(s) > 0) <==> (s in im(M))` over `GF(3)`.
2. **Part B — Full Structure (`big_phi`, distinctions, relations) & `maximal_complex()` inside vs outside `im(M)` (`n = 4, 5`):**
   - Inside `im(M)` (40 states): `mean_phi_s = 0.4416`, `mean_big_phi = 21.3959`, `mean_distinctions = 6.000`, `mean_relations = 181.300`; whole-system maximal complex in **80.0%** of states (mean size `4.200`).
   - Outside `im(M)` (48 states): `mean_phi_s = 0.0000`, `mean_big_phi = 2.0005` (10.7x drop), `mean_distinctions = 2.354`, `mean_relations = 13.188` (13.7x drop); whole-system complex **0.0%**, while small autonomous proper sub-complexes survive in **70.8%** of states (mean size `1.083`, `mean_mc_phi = 0.1505`).
3. **Part C — Multi-Step Markov Power `M^t` (`t = 1, 2, 3`, `n = 5`):**
   - Whenever `M^t` remains strongly connected (`gid = 3`), `(phi_s(s, t) > 0) <==> (s in im(M^t))` holds **100.0%** across all 32 states as `rank(M^t)` shrinks from `4 → 3 → 3` (`TP = 16/8/8, FP = 0, TN = 16/24/24, FN = 0`). When `M^t` loses strong connectivity (`gid = 0, 1, 2` at `t >= 2`), all 32 states collapse to `phi_s = 0`.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
