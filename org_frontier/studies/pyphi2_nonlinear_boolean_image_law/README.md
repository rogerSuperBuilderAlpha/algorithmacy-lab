# Beyond Linear Z/mZ: Nonlinear Degree-2 Boolean Maps (AND + XOR ANF)

Tests whether the linear `Z/mZ` image-membership law (`phi_s(s) > 0 <=> s in im(F)`) extends to nonlinear degree-2 Boolean maps (`AND + XOR`, `OR + XOR`, `NAND`, quadratic ANF) across **18 strongly connected maps** (12 at `n = 4` over all 16 states = 192; 6 at `n = 5` over all 32 states = 192; total **384** exact `IIT_4_0_2026` evaluations).

## Key Results (Exact Linear-vs-Nonlinear Boundary)

1. **Necessity nearly survives nonlinearity (`98.86%` precision):** **16/18** nonlinear maps have **zero false positives** (`fp = 2` across `103` out-of-image states, both on pure `AND`/`NAND` rings; `173/175` positive states lie inside `im(F)`).
2. **Sufficiency breaks under nonlinearity (`61.57%` recall, `108` false negatives):** Nonlinear `AND`/`OR` gates induce state-dependent canalization (when `s_j = 0`, `s_j AND s_k = 0` severs the causal link from `s_k` in that state), creating zero-cost cuts even for states inside `im(F)`.
3. **5/18 nonlinear `AND+XOR` maps still achieve 100.00% exact match** (`n4_nlfsr_bijective_b`, `n4_shift_and_xor_b`, `n5_shift_and_xor_cycle`, `n5_mixed_and_or_xor`, `n5_mobius_and_xor`), pinning down the exact boundary between linear `Z/mZ` universality (100% necessity & sufficiency) and nonlinear Boolean canalization.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_nonlinear_boolean_image_law/study.py
```
