# Multi-Speed Governance and Optimal Cadence (tau = 1, 2, 3, 4)

Models multi-speed platform organizations in which algorithmic intermediaries respond rapidly (low inertia) while human controllers respond slowly (high inertia or delayed consensus feedback), evaluated across temporal grains `tau = 1, 2, 3, 4` under both `IIT_4_0_2023` and `IIT_4_0_2026`.

## Key Results

1. **Slow human governance creates an interior optimal timescale `tau* = 2` agreed upon by both formalisms (`n = 4`):** On `slow_human_governance_n4` (`p_stay_slow = 0.88`, `p_stay_fast = 0.05`), both `IIT_4_0_2023` and `IIT_4_0_2026` yield `tau* = 2` (`phi_s`: `0.031979 -> 0.034347 -> 0.019682 -> 0.010311`), while `big_phi` grows 70x from `13.98` (`tau = 1`) to `980.33` (`tau = 4`).
2. **Formalism disagreement on `tau*` under fast uniform and exact-delay loops:** On `uniform_fast_control_n4`, `IIT_4_0_2023` peaks at `tau* = 1` (`1.004519`) whereas `IIT_4_0_2026` peaks at `tau* = 3` (`0.515112` vs `0.474996` at `tau = 1`) because the 2026 intrinsic-information requirement selectively lowers `phi_s` at `tau = 1`. On `exact_delay_consensus_n4` (evaluated via exact `pyphi.timescale.run_tpm` across all `tau = 1..4`), `IIT_4_0_2023` peaks at `tau* = 3` (`1.093109`, 5.67x `tau = 1`), whereas `IIT_4_0_2026` yields `0.0`.
3. **Macro temporal coarse-graining selects `update_grain = 3` on the slow controller under `IIT_4_0_2026`:** On `slow_human_governance_n4`, `pyphi.macro.complexes(..., max_update_grain=3)` selects `update_grain = 1` on `uniform_fast_control_n4` under both formalisms, but selects `MacroUnit(constituents=[0], update_grain=3)` (`phi_s = 0.185292`) under `IIT_4_0_2026` on `slow_human_governance_n4`.
4. **Six-unit 3-tier platform (`n = 6`):** Both formalisms agree on `tau* = 1` (`0.225588` uniform, `0.038239` slow), and under `IIT_4_0_2026` the maximal complex shifts from fast workers `[4, 5]` (`0.098306`) at `tau = 1` to slow controllers `[0, 1]` at `tau = 2, 3, 4` (`0.041389 -> 0.080647 -> 0.103289`).

## Reproduce

```bash
/tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_multispeed_governance_timescale/study.py
```
