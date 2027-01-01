# Large-n Accountability-Density Threshold (n = 12, 16, 20, 24)

Extends Round 44's minimal escape-intervention study to large 3-tier Mobius platforms (`n = 12, 16, 20, 24`, with `m = n // 4` controllers, `m` intermediaries, and `2m` workers) under PR #187 `IIT_4_0_2026` with `mip_search="UPPER_BOUND"`.

## Key Results

1. **Siloed platforms exhibit an exact all-or-nothing threshold at `f = 1.0`:** Across every size `n = 12, 16, 20, 24` and both Threat and Blackmail baselines (8/8 sweeps), whole-system `phi_s` remains strictly `0.000000` for `k = 0, 1, ..., m - 1` because any single unaccountable channel admits a zero-cost unidirectional cut, jumping to positive `phi_s` only when all `m` controller channels are closed (`f = 1.0`).
2. **Lateral worker and intermediary solidarity converts the cliff into a single-link threshold (`f = 1/m`):** With cross-channel rings (`ring_connected`), `f = 0` still fails (`phi_s = 0.000000`), confirming that lateral solidarity alone cannot break coercive cooptation at scale, but closing even one controller channel (`k = 1`, `f = 1/m`) immediately turns whole-system `phi_s > 0` across all 8/8 sweeps (e.g., `n = 24` Threat: `0.000068` at `k = 1/6`, `0.000190` at `k = 6/6`, `specified_state_certified = True`).
3. **Independent audit across all controllers restores positive `phi_s` at every scale:** Adding direct audit links `w_{i,0} -> c_i` across all `m` controllers on the siloed `f = 0` baseline yields strictly positive `phi_s` on all 8/8 runs (e.g., `n = 24`: `0.000330` Threat, `0.001063` Blackmail, `specified_state_certified = True`, outperforming the intermediary-routed `f = 1.0` loop).

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_cooptation_escape_scaling/study.py
```
