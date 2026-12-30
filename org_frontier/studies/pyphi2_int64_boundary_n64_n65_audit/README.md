# The 64-Bit Boundary Audit (n = 48, 63, 64, 65; 2^65 = 3.69e19 States)

Audits PR #187's `FactoredTPM` + `mip_search="UPPER_BOUND"` (`IIT_4_0_2026`, fan-in `<= 3`) across the 64-bit integer boundary (`n = 48, 63, 64, 65`, up to `2^65 = 3.69 x 10^19` states) on `coercive_capture` vs `deliberative_ring_3` at `d = 0` and `d = 1`.

## Key Results

1. **Zero `int64`/`uint64` overflows or crashes past `2^64`:** All `8/8` runs through `n = 65` succeed with finite, non-negative `phi_s` (`n_errors = 0`, `int64_overflow_detected = false`).
2. **Coercive capture remains identically `0.0`** at every scale `n = 48, 63, 64, 65` (`d = 0` and `d = 1`).
3. **Circulant `GF(2)` divisibility law verified at 36.9 quintillion states:** For the 3-parent parity ring `(u-1, u, u+1)`, `M` is singular mod 2 iff `3 | n`. At `n = 48` and `n = 63` (`3 | n`), `d = 1` falls outside `im(M)` and yields exact `0.0`, whereas at `n = 64` (`1.31824e-05`) and `n = 65` (`3.5293e-06`), `M` is full-rank mod 2 and `d = 1` survives with exact `phi_d1 == phi_d0`.

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_int64_boundary_n64_n65_audit/study.py
```
