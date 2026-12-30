# Prime Field GF(7) and Composite Ring Z/4Z (Zero-Divisor) Extension of the Algebraic Integration Law

Tests `phi_s(s) > 0 <=> s in im(M) (mod m)` under `IIT_4_0_2026` (tiny state jitter `<= 0.0012`) across both the prime field `GF(7)` (`state_space = (7, 7, 7)`, 343 states x 4 matrices = `1,372` states) and the composite ring `Z/4Z` (`state_space = (4, 4, 4)`, 64 states x 6 matrices = `384` states, including 2 zero-divisor matrices with `det = 2 mod 4` and `|im(M)| = 32`).

## Key Results

1. **`GF(7)`:** **1,372 / 1,372 = 100.00%** exact match (`tp = 1078, tn = 294, fp = 0, fn = 0`).
2. **Composite ring `Z/4Z`:** **384 / 384 = 100.00%** exact match (`tp = 224, tn = 160, fp = 0, fn = 0`), including **128 / 128 = 100.00%** (`tp = 64, tn = 64`) on the two zero-divisor `det = 2 (mod 4)` matrices whose image has cardinality `32` (not a power of 4).
3. **Generalization to finite rings `Z/mZ`:** Confirms that the image-membership integration law holds beyond prime fields `GF(p)`, extending cleanly to composite rings with zero-divisors.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_gf7_and_z4_composite_ring_law/study.py
```
