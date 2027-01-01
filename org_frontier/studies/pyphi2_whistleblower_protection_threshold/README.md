# Whistleblower Protection & Retaliation-Risk Threshold (n = 6 Micro/Macro/AC + n = 16..24 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`, `mip_search="UPPER_BOUND"`).

## Model
Three-tier organization under coercive suppression with a whistleblower channel:
- Tier 0 (Executive/board controllers): `[0, 1]` at `n = 6` (~1/3 at large `n`)
- Tier 1 (Compliance/intermediaries): `[2, 3]` at `n = 6` (~1/3 at large `n`)
- Tier 2 (Frontline workers): `[4, 5]` at `n = 6` (~1/3 at large `n`)

Parameter `p_protect in {0.0, 0.25, 0.50, 0.75, 1.0}` sweeps non-retaliation / effective transmission probability (retaliation suppresses the channel with probability `1 - p_protect`).

## Main Results
1. Part A (`n = 6`, `IIT_4_0_2023` and `IIT_4_0_2026`):
   - `p_protect in {0.00, 0.25, 0.50}` (retaliation risk >= 50%): micro `phi_s = 0.0000` under both 2023 and 2026; `maximal_complex()` and `macro.complexes()` remain captured by executives (`[[0, 1]]` at `0.1521` under 2026 and `0.7059` under 2023 at `p = 0.00`).
   - Sharp protection threshold at `p_protect = 0.75` (retaliation risk <= 25%): micro `phi_s = 0.1024` under both 2023 and 2026, and `macro.complexes()` breaks executive capture into a compliance-worker coalition `[[2, 4], [3, 5]]` (`0.2815` under 2026, `0.2822` under 2023; 2.75x micro).
   - `p_protect = 1.00` (zero retaliation): micro `phi_s = 0.7750`, unifying all 6 units `[0, 1, 2, 3, 4, 5]`.
   - Actual causation (`actual.account`): top-down `Exec -> Worker` alpha falls monotonically `6.03 -> 4.76 -> 3.36 -> 1.79 -> 0.00` (`asym = +1.00` through `0.75`, `0.00` at `1.00`).
2. Part B (Large-`n` scaling `n = 16, 20, 24`, `UPPER_BOUND`, `specified_state_certified = True` on all 10 runs at `n = 24`):
   - Unanimous `phi_s` turns positive by `p = 0.25` (`0.0063` / `0.0013` / `0.0053`) and reaches `0.0613` at `n = 24, p = 1.00`.
   - Single-whistleblower dissent (`d = 1`): collapses to `0.0000` for all `p_protect < 1.00` at every size; ONLY `p_protect = 1.00` survives `d = 1` dissent (`0.1135` at `n = 16`, `0.0586` at `n = 20`, `0.0302` at `n = 24`, `certified = True`).
3. Deterministic parity: re-run verified `0.00e+00` max diff (0 mismatches) in `14.4-16.0 s`.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
