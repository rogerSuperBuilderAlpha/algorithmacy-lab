# Platform Content Moderation & Appeals Governance (n = 6 Micro/Macro/AC + n = 16, 20 Scaling)

PR #187 target: `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`, `mip_search="UPPER_BOUND"`).

## Model
Three-tier moderation stack:
- Tier 0 (Policy / Trust & Safety controllers): `[0, 1]` at `n = 6` (~1/3 at large `n`)
- Tier 1 (Automated classifiers / rankers): `[2, 3]` at `n = 6` (~1/3 at large `n`)
- Tier 2 (Creators / users): `[4, 5]` at `n = 6` (~1/3 at large `n`)

## Main Results
1. `opaque_shadowbanning` vs `rubber_stamp_appeal_bot`:
   - Both produce identical IIT integration: whole-system `phi_s = 0.0000` at `n = 6, 16, 20`, `maximal_complex = 0.1402 [0, 1]`, and policy-only macro capture `[[0, 1]]` (`0.1521` under 2026, `0.7059` under 2023).
   - A nominal appeal bot with zero policy-update feedback adds minor token-level AC (`bu = 0.76`, `asym = +0.76` vs `+1.00`) while leaving whole-system integration and macro capture completely unchanged.
2. `binding_oversight_board`:
   - Breaks policy-only capture: micro `phi_s = 0.0462` (both 2023 and 2026), macro unifies all 3 tiers `[[0, 2], [1, 3], [4, 5]]` at `0.3149` (6.8x micro) under 2026 (`[[2, 4]]` `0.3395` under 2023), and AC becomes balanced (`td = 4.78, bu = 4.92, asym = -0.01`).
   - Scales with positive unanimous `phi_s` at `n = 16` (`0.0050`) and `n = 20` (`0.0016`), collapsing to `0.0000` on `d = 1` creator appeal.
3. `deliberative_community_notes`:
   - Jumps 16.8x over `binding_oversight_board` to `phi_s = 0.7750` (both 2023 and 2026), unifying all 6 units `[0, 1, 2, 3, 4, 5]`, symmetric AC (`0.00`).
   - Survives `d = 1` creator appeal at `n = 16` (`0.1135`, `d1 = 0.1137`) and `n = 20` (`0.0582`, `d1 = 0.0587`).
4. Deterministic parity: re-run verified `0.00e+00` max diff (0 mismatches) in `14.3-15.6 s`.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
