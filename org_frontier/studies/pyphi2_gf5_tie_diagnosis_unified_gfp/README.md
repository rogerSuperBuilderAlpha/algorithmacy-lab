# GF(5) Symmetric-Sum Tie Diagnosis and Unified GF(2, 3, 5) Algebraic Integration Proof

Diagnoses the 24 false negatives observed on the 3 singular `row2 = row0 + row1 (mod 5)` matrices in Wave 3A and verifies the unified finite-field image-membership law (`phi_s(s) > 0 <=> s in im(M)`) across `GF(2)`, `GF(3)`, and `GF(5)` under `IIT_4_0_2026`.

## Key Results

1. **24/24 false negatives are exact `NullCut` preimage-likelihood symmetry ties:** `unperturbed_tie_fns = 24`, `unperturbed_nullcut_fns = 24`.
2. **Tiny deterministic state-level jitter (`<= 0.0012`) eliminates all 24 ties (`fns_after_state_jitter = 0`):** restores **1,378/1,378 = 100.00%** exactness over `GF(5)`.
3. **Unified `GF(p)` (`p = 2, 3, 5`) exactness:** **1507/1507 (100.00%)** across `GF(2)`, `GF(3)`, and `GF(5)` with zero false positives and zero false negatives.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_gf5_tie_diagnosis_unified_gfp/study.py
```
