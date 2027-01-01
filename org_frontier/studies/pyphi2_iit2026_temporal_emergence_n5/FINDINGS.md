# Findings: Study 29 — Temporal Emergence via Timescale Differentiation under IIT 4.0 (2026) (n = 5)

**Date:** 2026-12-29
**PyPhi targets:** `main` (`bffcf18ea`) vs PR #185 (`20f48af6b`)
**Evaluations:** 288 SIA evaluations (3 regimes x 4 noise levels x 3 timescales x 4 states x 2 formalisms) + 9 unit-permutation invariance checks.

## Verification & Parity
- **Differential parity (`main` vs PR #185):** 0/288 differences (`max |delta phi_s| = 4.44e-16`, `0` `normalized_phi` diffs).
- **Invariance checks:** 0/9 failures on both `main` and PR #185.
- **Performance:** PR #185 ran in `17.06s` (`16.19 MB` peak) vs `main` `31.53s` (`19.67 MB` peak) — **1.85x faster** and **1.21x lower peak memory**.

## Hypothesis Outcomes
- **H1 (Temporal emergence at low noise under 2026) — CONFIRMED:**
  - On `shift_deliberation` at `eps = 0.01`, `IIT_4_0_2026` mean `phi_s` rises monotonically with timescale: `t1 = 0.0725 -> t2 = 0.1549 (2.14x) -> t3 = 0.2468 (3.40x)`, whereas `IIT_4_0_2023` falls monotonically: `1.8744 -> 1.7203 -> 1.3865`. At `eps = 0.03`, 2026 rises `0.2197 -> 0.4637 -> 0.5497 (2.50x)` while 2023 falls `1.6420 -> 1.2704 -> 0.7217`.
  - On `inspiration_reason`, 2026 peaks at `t = 2`: at `eps = 0.01`, `0.0691 -> 0.2004 (2.90x) -> 0.1754`; at `eps = 0.03`, `0.2103 -> 0.5363 (2.55x) -> 0.1096`. (Note: `inspiration_reason` also shows a smaller `t = 2` bump under 2023 at `eps = 0.01, 0.03`.)
- **H2 (Reversal at moderate noise) — CONFIRMED:** At `eps = 0.16`, stepping from `t = 1` to `t = 2, 3` strictly decreases mean `phi_s` under both formalisms across all 3 regimes (`shift_deliberation`: `0.6260 -> 0.1228 -> 0.0266`; `inspiration_reason`: `0.2645 -> 0.0750 -> 0.0009`).
- **H3 (Conjunctive collapse at coarse timescales) — CONFIRMED:** `pure_threat` collapses to `0.0000` at `t = 2, 3` for `eps = 0.01, 0.03` and remains below `shift_deliberation` and `inspiration_reason` at every coarse timescale.
