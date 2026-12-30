# Human-in-the-Loop vs Rubber-Stamp AI Oversight (n = 6 Micro/Macro/AC + n = 16..24 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`, `mip_search="UPPER_BOUND"`).

## Model
Three-tier AI-human decision organization:
- Tier 0 (AI models): `[0, 1]` at `n = 6` (first ~1/3 at large `n`)
- Tier 1 (Automated scoring/routing): `[2, 3]` at `n = 6` (middle ~1/3 at large `n`)
- Tier 2 (Human overseers): `[4, 5]` at `n = 6` (final ~1/3 at large `n`)

Parameter `alpha_human in {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}` sweeps human substantive override and upward feedback authority from pure rubber-stamp automation bias (`0.0`) to full co-governed human-in-the-loop oversight (`1.0`).

## Main Results
1. Part A (`n = 6`, `IIT_4_0_2023` and `IIT_4_0_2026`):
   - `alpha_human in {0.00, 0.10, 0.25, 0.50}`: whole-system micro `phi_s = 0.0000` under both 2023 and 2026; both `maximal_complex()` and `pyphi.macro.complexes()` remain captured strictly by the AI tier (`[0, 1]`, `[[0, 1]]`, or single AI unit). At `alpha = 0.00`, macro winner is `[[0, 1]]` (`0.1521` under 2026, `0.7059` under 2023).
   - Sharp oversight threshold at `alpha_human = 0.75`: whole-system micro `phi_s` turns positive (`0.1024` under both 2023 and 2026), and `macro.complexes()` breaks AI-only capture into a router-human coalition `[[2, 4], [3, 5]]` (`0.2815` under 2026, `0.2822` under 2023; 2.75x micro).
   - `alpha_human = 1.00` (co-governed AI): micro `phi_s = 0.7750` (7.57x the `0.75` value), unifying all 6 units `[0, 1, 2, 3, 4, 5]` as the global maximal complex under both 2023 and 2026.
   - Actual causation (`actual.account`): top-down `AI -> Human` alpha drops monotonically `6.03 -> 5.54 -> 4.76 -> 3.36 -> 1.79 -> 0.00` (`asym = +1.00` through `0.75`, `0.00` at `1.00`).
2. Part B (Large-`n` scaling `n = 16, 20, 24`, `UPPER_BOUND`, `specified_state_certified = True` on all 8 runs at `n = 24`):
   - `rubber_stamp` (`0.00`): `phi_s = 0.0000` at all sizes (`0.031-0.910 s`).
   - `weak_review` (`0.10`): near-zero unanimous (`0.0015 -> 0.0003 -> 0.0005`), collapses to `0.0000` on `d = 1` human override.
   - `substantive_hitl` (`0.50`): positive unanimous (`0.0732 -> 0.0330 -> 0.0174`), collapses to `0.0000` on `d = 1` human override.
   - `co_governed_ai` (`1.00`): `0.1132 -> 0.0584 -> 0.0301` unanimous (60x `weak_review` at `n = 24`) and the only regime surviving `d = 1` human override (`0.1132 -> 0.0585 -> 0.0304`, `0.265 s` at `n = 24`).
3. Deterministic parity: re-run verified `0.00e+00` max diff (0 mismatches) in `14.4-16.8 s`.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
