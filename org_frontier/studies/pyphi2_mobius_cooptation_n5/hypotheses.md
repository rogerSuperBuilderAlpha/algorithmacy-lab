# Pre-Committed Hypotheses — 5-Node Möbius Cooptation Architecture under PyPhi 2.0 (n = 5)

**Study path:** `org_frontier/studies/pyphi2_mobius_cooptation_n5/`
**Date:** 2026-12-28
**PyPhi target:** `wmayner/pyphi` `main` at `bffcf18e` (`2.0.0rc5.dev338+gbffcf18e`), cross-checked against PR #185 (`20f48af6`).

## Model

Five binary units representing a Möbius-form platform cooptation architecture:
- Unit 0 (`P`, Principal): updates from `(M, W)` via the regime gate.
- Unit 1 (`A`, Agent): updates from `(P, M)` via the regime gate.
- Unit 2 (`M`, Platform Mediator): updates from `(P, A, R)` via the regime gate.
- Unit 3 (`W`, Witness / Auditor): updates from `(A, M, R)` via the regime gate.
- Unit 4 (`R`, Peer / Market): updates from `(P, W)` via the regime gate.

Four cooptation regimes:
1. `threat_and`: conjunctive gate (all inputs must be 1).
2. `blackmail_asym`: asymmetric veto/leverage gate (fires when mediator/principal leverage is active and target does not defect, i.e., `in[0] and (not in[1])` for 2-input units and `(in[0] and in[1]) or (in[0] and not in[2])` for 3-input units).
3. `inspiration_maj`: strict/weak majority gate (`sum(inputs) >= ceil(k/2)`).
4. `reason_xor`: parity / XOR gate (`sum(inputs) % 2 == 1`).

Noise sweep: `eps in {0.0, 0.05, 0.10, 0.20, 0.35}`, independent output bit-flip noise. All 32 states evaluated for `phi_s` under `IIT_4_0_2023` and `IIT_4_0_2026`.

## Hypotheses

- **H1 (2026 deterministic collapse at n = 5):** At `eps = 0.0`, `mean phi_s = 0.0` across all 4 regimes under `IIT_4_0_2026`.
- **H2 (2026 regime ordering at `eps = 0.10`):** Under `IIT_4_0_2026` at `eps = 0.10`, `reason_xor` has the highest mean `phi_s` across all 32 states, exceeding `threat_and`, `blackmail_asym`, and `inspiration_maj`.
- **H3 (2026 compression):** For every network in the 20-network grid, `mean phi_s(2026) <= mean phi_s(2023) + 1e-9`.
- **H4 (Invariance controls):** Across 64 unit-permutation checks and 64 binary state-relabeling checks (`0 <-> 1` on unit 0) at `eps = 0.05`, `phi_s` is invariant to `1e-6` on both `main` and PR #185.
