# Ultra-Scale n = 32, 36, 40 (1.1 Trillion States) Deliberative Frontier and int32 Audit

Pushes PR #187's `FactoredTPM` + `mip_search="UPPER_BOUND"` (`IIT_4_0_2026`) past the 32-bit state-space boundary to `n = 32` (`4.29B` states), `n = 36` (`68.7B` states), and `n = 40` (`1,099,511,627,776` = 1.1 trillion states) under deliberative noisy-parity dynamics (fan-in `<= 4`) across 4 institutional topologies (`coercive_capture`, `flat_peer_ring`, `bidirectional_hierarchy`, `mobius_heterarchy`) at both `d = 0` and `d = 1`.

## Key Results

1. **Zero `int32`/`uint32` overflow or solver crashes past `2^32`:** `n_runs = 12`, `n_errors_or_overflows = 0` up to `n = 40` (`1.10T` states).
2. **Coercive capture stays identically `0.00000000`** across all `n = 32, 36, 40` (`d = 0` and `d = 1`).
3. **Mobius heterarchy leads at `n = 40` (1.1T states) and survives `d = 1` dissent:** `n = 40` `d = 0` `phi_s = 0.00631953` (**2.1444x** `flat_peer_ring` `0.00294696`), and `d = 1` dissent `phi_s = 0` (`all_mobius_positive_d0_and_d1 = false`).

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_ultra_scale_n32_to_n40_trillion/study.py
```
