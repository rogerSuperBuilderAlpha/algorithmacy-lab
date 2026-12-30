# Pre-Registered Hypotheses: Study 29 — Temporal Emergence via Timescale Differentiation under IIT 4.0 (2026) (n = 5)

**Study ID:** `pyphi2_iit2026_temporal_emergence_n5`
**Date:** 2026-12-29
**Formalisms:** `IIT_4_0_2026` and `IIT_4_0_2023`
**PyPhi targets:** `main` (`bffcf18e`) and PR #185 (`20f48af6`)

## Setup
Five binary units evaluated at timescales `t in (1, 2, 3)` (marginalized via `dense_time`, rounded to 12 decimals to preserve exact ring/topology symmetry) across 3 architectures:
- `shift_deliberation`: cyclic shift + mediator feedback (bijective at `eps = 0`)
- `inspiration_reason`: mixed threshold + parity deliberation
- `pure_threat`: conjunctive unanimity / AND compliance

Noise grid: `eps in (0.01, 0.03, 0.08, 0.16)`, 4 states `[(0,0,0,0,0), (1,1,1,1,1), (1,0,1,0,1), (1,1,0,0,1)]`, 2 formalisms = 288 SIA evaluations + 9 permutation invariance checks.

## Hypotheses
- **H1 (Temporal emergence at low noise under 2026):** At `eps = 0.01`, stepping from `t = 1` to `t = 2` or `t = 3` *increases* mean `phi_s` under `IIT_4_0_2026` on `shift_deliberation` and `inspiration_reason` (compounded noise relaxes the binding differentiation cap), whereas under `IIT_4_0_2023` stepping from `t = 1` to `t = 2, 3` *decreases* mean `phi_s`.
- **H2 (Reversal at moderate noise):** At `eps = 0.16` (where differentiation no longer binds at `t = 1`), stepping to `t = 2, 3` *decreases* mean `phi_s` under both `IIT_4_0_2026` and `IIT_4_0_2023`.
- **H3 (Conjunctive collapse at coarse timescales):** For `pure_threat`, multi-step compounding degrades conjunctive signal faster than it relaxes differentiation, keeping `phi_s` below `shift_deliberation` and `inspiration_reason` at `t = 2, 3`.
