# Pre-Committed Hypotheses — Multivalued (Ternary) Cooptation Triad under PyPhi 2.0 (n = 3, alphabet = (3, 3, 3))

**Study path:** `org_frontier/studies/pyphi2_multivalued_triad_cooptation_n3/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against PR #185 (`20f48af6`).

## Model

Three ternary units `(P, M, A)` with state alphabet `{0 = exit/defect, 1 = comply, 2 = contest/voice}` (27 joint states), constructed via PyPhi 2.0 factored `marginals=` TPMs. Each unit receives inputs from the other two units in the triad.

Four ternary cooptation regimes:
1. `threat_clamp`: `min(a, b)` (coercive bottleneck; any defection drags output down).
2. `blackmail_asymmetry`: `2` if `a == 2 and b == 0` else (`1` if `a >= 1` else `0`) (asymmetric leverage).
3. `inspiration_consensus`: `round((a + b) / 2)` (averaging/consensus).
4. `reason_mod3`: `(a + b) % 3` (cyclic modular parity — maximum conditional entropy across ternary states).

Noise sweep: `eps in {0.0, 0.05, 0.10, 0.20}` (symmetric off-target noise `eps / 2` on each of the two non-target states). All 27 states evaluated for `phi_s`, plus 9 diagonal/mixed states for full `big_phi`, under both `IIT_4_0_2023` and `IIT_4_0_2026`.

## Hypotheses

- **H1 (2026 deterministic collapse on ternary substrates):** At `eps = 0.0`, `mean phi_s = 0.0` across all 4 regimes under `IIT_4_0_2026`.
- **H2 (Ternary `reason_mod3` dominance at `eps = 0.10`):** Under `IIT_4_0_2026` at `eps = 0.10`, `reason_mod3` yields higher mean `phi_s` than `threat_clamp`, `blackmail_asymmetry`, and `inspiration_consensus`.
- **H3 (2026 compression on multivalued substrates):** For every network in the 16-network grid, `mean phi_s(2026) <= mean phi_s(2023) + 1e-9`.
- **H4 (Ternary state-relabeling and unit-permutation invariance):** Under cyclic relabeling `0 -> 1 -> 2 -> 0` on unit 0 and cyclic unit permutation `(1, 2, 0)` at `eps = 0.10`, `phi_s` is invariant to `1e-6` across all 32 checks on both `main` and PR #185.
