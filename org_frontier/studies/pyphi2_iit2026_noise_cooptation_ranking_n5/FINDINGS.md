# Findings: Study 27 — IIT 4.0 (2026) Noise-Cooptation Ranking and Conjunctive Suppression (n = 5)

**Date:** 2026-12-29
**PyPhi targets:** `main` (`bffcf18ea`) vs PR #185 (`20f48af6b`)
**Evaluations:** 320 SIA evaluations (4 regimes x 10 noise levels x 4 states x 2 formalisms) + 12 unit-permutation invariance checks.

## Verification & Parity
- **Differential parity (`main` vs PR #185):** 0/320 differences (`max |delta phi_s| = 4.44e-16`, `max |delta normalized_phi| = 5.55e-17`).
- **Invariance checks:** 0/12 failures on both `main` and PR #185.
- **Performance:** PR #185 ran in `24.72s` (`7.80 MB` peak) vs `main` `55.97s` (`11.32 MB` peak) — **2.26x faster** and **1.45x lower peak memory**.

## Hypothesis Outcomes
- **H1 (Deterministic collapse) — CONFIRMED:** At `eps = 0.0`, mean `phi_s = 0.0000` across all 4 regimes under `IIT_4_0_2026`, whereas `IIT_4_0_2023` yields `2.5000` (`pure_threat`), `0.7075` (`inspiration_reason`), and `1.0000` (`pure_reason`).
- **H2 (Low-noise conjunctive suppression & ranking reversal) — CONFIRMED ON MEAN, NUANCED AT UNANIMITY:**
  - At `eps = 0.01`, `IIT_4_0_2026` completely reverses the `IIT_4_0_2023` ranking: under 2023, `pure_threat` leads (`1.1648`) > `inspiration_reason` (`0.6707`) > `pure_reason` (`0.2461`). Under 2026, `inspiration_reason` leads (`0.0691`, **463x** higher than `pure_threat`) > `pure_reason` (`0.0181`, **121x** higher than `pure_threat`) > `pure_threat` (`0.000149`).
  - At the unanimity state `(1,1,1,1,1)` at `eps = 0.01`, `pure_threat` drops by **7,796x** from 2023 (`4.6592`) to 2026 (`5.9767e-4`) due to higher-order cause-differentiation binding, while `pure_reason` has `0.0` at `(1,1,1,1,1)` (odd-parity symmetry tie on 5-unit XOR ring).
- **H3 (Inverted-U noise optima differ by regime) — CONFIRMED:**
  - Every integrated regime shows a unimodal inverted-U under `IIT_4_0_2026`:
    - `inspiration_reason`: peak `0.4055` at `eps* = 0.06`
    - `pure_reason`: peak `0.1886` at `eps* = 0.10`
    - `pure_threat`: peak `0.1159` at `eps* = 0.20`
  - At high noise (`eps = 0.28`), `pure_threat` (`0.1103`) overtakes both `inspiration_reason` (`0.0948`) and `pure_reason` (`0.0501`) under `IIT_4_0_2026`.
