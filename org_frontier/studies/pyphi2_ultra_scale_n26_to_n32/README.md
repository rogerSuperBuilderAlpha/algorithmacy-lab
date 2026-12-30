# Ultra-Scale n = 26, 28, 30, 32 (4.29 Billion States) Frontier

Pushes PR #187's `FactoredTPM` + `mip_search="UPPER_BOUND"` (`IIT_4_0_2026`) to `n = 26, 28, 30, 32` (up to `2^32 = 4,294,967,296` states) across 4 bounded-fan-in (`<= 4`) institutional topologies (`coercive_capture`, `flat_peer_ring`, `bidirectional_hierarchy`, `mobius_heterarchy`) at both `d = 0` (consensus) and `d = 1` (single worker dissent).

## Key Results

1. **Zero errors, zero OOMs, 100% certified up to `n = 32` (`4.29B` states):** All 16 runs complete cleanly with `specified_state_certified = True`.
2. **Coercive capture stays identically `0.00000000`** at every scale `n = 26..32` (`d = 0` and `d = 1`).
3. **All three reciprocal topologies remain strictly positive and certified at `n = 32`:** `flat_peer_ring` (`9.316e-05`), `bidirectional_hierarchy` (`2.022e-05`), and `mobius_heterarchy` (`1.758e-05`). Under fixed-weight ferromagnetic Ising (where denser degree increases effective field), the 3-parent ring retains the largest `phi_s` at `n = 32`, while all three collapse to `0.0` at `d = 1` (consistent with the ferromagnetic dissent-collapse law).

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_ultra_scale_n26_to_n32/study.py
```
