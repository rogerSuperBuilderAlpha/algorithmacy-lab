# Four-Mode Cooptation & Stark's Möbius Form (n = 6 Micro/Macro/AC + n = 14..24 Scaling)

**PR #187 target:** `2.0.0rc5.dev1374+g404a74b81` (`IIT_4_0_2023`, `IIT_4_0_2026`, `pyphi.macro.complexes`, `pyphi.actual.account`).

## Main Results
1. **Part A — 6-unit Platform-Intermediary-Worker Network (`controllers=[0,1]`, `intermediaries=[2,3]`, `workers=[4,5]`):**
   - **Pure Threat:** micro `phi_s = 0.0000`, macro winner collapses onto **controllers only** `[[0, 1]]` (`0.1812`), AC directional asymmetry **`+1.00`** (`td = 6.03, bu = 0.00`).
   - **Pure Blackmail:** micro `phi_s = 0.0000`, macro winner collapses onto **controllers only** `[[0, 1]]` (`0.2147`), AC directional asymmetry **`+1.00`** (`td = 3.61, bu = 0.00`).
   - **Pure Inspiration:** micro `phi_s = 0.0703` (collapses to `0.0000` at `d = 1`), **macro unifies all 3 tiers** `[[0, 1], [2, 3], [4, 5]]` at **`0.1489`** (2.1x micro), AC symmetric (`td = 6.14, bu = 6.14, asym = 0.00`).
   - **Pure Reason:** micro **`phi_s = 0.7750`** (11x Inspiration), unifies all 6 units across all 3 tiers, AC symmetric (`0.00`).
   - **Coercive → Deliberative Sweep (`w = 0.00 → 1.00`):** AC directional asymmetry drops monotonically `+1.00 → +0.46 → +0.31 → +0.16 → 0.00`; pairwise blends with Inspiration (`threat+inspiration = 0.0271`, `blackmail+inspiration = 0.0174`) sustain weak micro `phi_s` while macro still collapses onto controllers `[[0, 1]]`.
2. **Part B — Large-`n` Cooptation Scaling (`n = 14, 16, 20, 24`, `UPPER_BOUND`):**
   - `threat` & `blackmail`: `phi_s = 0.0000` across all sizes (`0.014–0.606 s`).
   - `inspiration`: positive unanimous (`0.0145 → 0.0083 → 0.0028 → 0.0009`), collapses to `0.0000` at `d = 1` at every size.
   - `reason`: `0.3009` (`n=14`), `0.1115` (`n=16`), `0.1193` (`n=20`), `0.0303` (`n=24`, 33.7x Inspiration); survives `d = 1` dissent at full-rank sizes (`0.3027` at `n=14`, `0.1184` at `n=20`); `specified_state_certified = True` on all 4 modes at `n = 24` in `0.022–0.138 s`.

## Reproduce
```bash
PYPHI_WELCOME_OFF=1 /tmp/venv-pyphi-pr187/bin/python study.py
```
