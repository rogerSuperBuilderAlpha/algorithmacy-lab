# Hypotheses — Free-Riding, Sabotage, and Defection in Mediated Collectives (n = 4)

- **Study:** `org_frontier/studies/coalition_sabotage_free_riding_n4/`
- **Branch:** `study/dec17-sabotage-freeriding-n4`
- **Preregistered:** 2026-12-17 (committed prior to running any experiment)
- **Instrument:** Exact IIT 4.0 via PyPhi (`b78d0e342`, Python 3.13, stub `graphillion`)

## System Setup

We model a 4-node mediated collective with binary nodes `(P, A, B, C)` (indices `0, 1, 2, 3`):

- **Platform `P` (node 0)** aggregates peer states `(A_t, B_t, C_t)` into `P_{t+1}` under one of three collective rules `R`:
  1. `Quorum-2of3`: `f_P(A, B, C) = 1` iff `A + B + C >= 2` (majority / quorum coordination).
  2. `Unanimous-AND`: `f_P(A, B, C) = 1` iff `A = B = C = 1` (conjunctive / weakest-link coordination).
  3. `Division-of-Labor-XOR`: `f_P(A, B, C) = A ^ B ^ C` (complementary parity coordination).

  With execution noise `ε`:
  `Pr(P_{t+1} = 1 | A_t, B_t, C_t) = (1 - ε) * f_P(A_t, B_t, C_t) + ε * (1 - f_P(A_t, B_t, C_t))`.

- **Peers `A, B, C` (nodes 1, 2, 3)** respond to `P_t` via behavioral alignment parameter `s_i ∈ [-1, +1]`:
  `Pr(i_{t+1} = 1 | P_t) = 0.5 + 0.5 * (1 - 2ε) * s_i * (2 * P_t - 1)`.
  - `s_i = +1.0`: **Full cooperator** (`i_{t+1} = P_t` with error `ε`).
  - `s_i = 0.0`: **Pure coin-flip free-rider** (`Pr(i_{t+1} = 1 | P_t) = 0.5`, causally decoupled from `P`).
  - `s_i = -1.0`: **Active saboteur** (`i_{t+1} = 1 - P_t` with error `ε`, anti-correlates / inverts `P`).

- **Constant free-rider variants** (Block 2): Peer `C` ignores `P_t` and outputs a fixed bit with error `ε`:
  - `const0`: `Pr(C_{t+1} = 1 | P_t) = ε`.
  - `const1`: `Pr(C_{t+1} = 1 | P_t) = 1 - ε`.

- **Platform quarantine** (Block 4): `P` drops `C` from its aggregation rule, using 2-peer rules `AND(A, B)`, `OR(A, B)`, or `XOR(A, B)` with error `ε`, while `C` still observes `P` (`s_C = -1.0` or `0.0`).

For every cell in the grid, we compute exact IIT-4.0 `Φ_4` on the full 4-node system `{P, A, B, C}` and all 11 non-trivial subsets (`|S| >= 2`: 1 four-node, 4 three-node, 6 two-node) across all 16 system states. For each state, `top_ties` records all subsets attaining the maximum positive `Φ_4` (within `1e-9` bits).

## Experimental Grid (81 cells)

1. **Block 1 (Single-peer `s`-sweep, 36 cells):** 3 rules × 9 values `s_C ∈ {-1.0, -0.75, -0.5, -0.25, 0.0, +0.25, +0.5, +0.75, +1.0}` at `ε = 0.01` (27 cells), plus deterministic `ε = 0.0` at `s_C ∈ {-1.0, 0.0, +1.0}` across 3 rules (9 cells).
2. **Block 2 (Constant free-rider comparison, 6 cells):** 3 rules × `{const0, const1}` for `C` at `ε = 0.01`.
3. **Block 3 (Two-of-three defectors, 15 cells):** 3 rules × 5 profiles `(s_B, s_C) ∈ {(0, 0), (-1, -1), (-1, 0), (-0.5, -0.5), (+0.5, -0.5)}` with `s_A = +1.0` at `ε = 0.01`.
4. **Block 4 (Platform input quarantine, 6 cells):** 3 quarantined 2-peer rules `{AND(A,B), OR(A,B), XOR(A,B)}` × `s_C ∈ {-1.0, 0.0}` at `ε = 0.01`.
5. **Block 5 (Controls & noise robustness, 18 cells):**
   - **C1 (Peer symmetry `A ↔ B`, 6 cells):** 3 rules × `s_C ∈ {-1.0, 0.0}` with `A` and `B` indices swapped at `ε = 0.01`.
   - **C2 (All-free-rider null, 3 cells):** 3 rules × `s_A = s_B = s_C = 0.0` at `ε = 0.01`.
   - **C3 (Higher noise `ε = 0.10`, 9 cells):** 3 rules × `s_C ∈ {-1.0, 0.0, +1.0}` at `ε = 0.10`.

## Falsifiable Hypotheses

- **H1 (Free-rider expulsion and rule-dependent triad survival):**
  At `ε = 0.01` with a single coin-flip free-rider (`s_C = 0.0`), `max_state Φ_4(PABC) == 0.0` (within `1e-12`) for all 3/3 rules, and `C` appears in `top_ties` in `0/16` states for all 3/3 rules. Meanwhile, the cooperating triad `{P, A, B}` retains `max_state Φ_4(PAB) > 0.10` bits in `Quorum-2of3` and `Unanimous-AND`, but collapses to `max_state Φ_4(PAB) == 0.0` in `Division-of-Labor-XOR` (one-time-pad erasure).

- **H2 (Adversarial integration — active saboteur remains bound inside the 4-node collective):**
  At `ε = 0.01` with a single active saboteur (`s_C = -1.0`), `max_state Φ_4(PABC) > 0.10` bits for all 3/3 rules, and `{P, A, B, C}` appears in `top_ties` in at least `1/16` states for at least `2/3` rules—demonstrating that IIT-4.0 `Φ` measures causal entanglement rather than normative cooperation.

- **H3 (Parity symmetry vs. monotone asymmetry between cooperation and sabotage):**
  At `ε = 0.01`, in `Division-of-Labor-XOR`, `max_state Φ_4(PABC)` and `mean_pos Φ_4(PABC)` at `s_C = -1.0` match `s_C = +1.0` within `1e-9` bits. In the monotone rules (`Quorum-2of3`, `Unanimous-AND`), active sabotage (`s_C = -1.0`) shifts `max_state Φ_4(PABC)` by at least `10%` relative to `s_C = +1.0` in at least `1/2` rules.

- **H4 (V-shaped coupling profile centered at `s = 0`):**
  Across the 9-point sweep `s_C ∈ [-1, +1]` at `ε = 0.01`, `max_state Φ_4(PABC)` attains its strict global minimum (`0.0`) at `s_C = 0.0` for all 3/3 rules, and is monotonically non-decreasing in `|s_C|` on both `s_C ≥ 0` and `s_C ≤ 0` (tolerance `1e-9`) for at least `2/3` rules.

- **H5 (Constant free-rider split — veto vs. identity vs. parity rescue):**
  At `ε = 0.01`, constant free-riders (`const0`, `const1`) yield `max_state Φ_4(PABC) == 0.0` across all `6/6` `(rule, const)` cells, while splitting `{P, A, B}` sharply by rule:
  (a) In `Unanimous-AND`, `const0` collapses `max_state Φ_4(PAB) < 0.01` (veto), whereas `const1` preserves `max_state Φ_4(PAB) > 0.50` (identity);
  (b) In `Division-of-Labor-XOR`, both `const0` and `const1` rescue `max_state Φ_4(PAB) > 0.50` (breaking the coin-flip one-time pad).

- **H6 (Two-of-three defection and platform input quarantine):**
  (a) At `ε = 0.01`, two active saboteurs (`s_B = s_C = -1.0`) maintain `max_state Φ_4(PABC) > 0.10` in at least `2/3` rules, whereas two coin-flip free-riders (`s_B = s_C = 0.0`) collapse `max_state Φ_4(PABC) == 0.0` in `3/3` rules;
  (b) Platform input quarantine (`P` ignores `C` via 2-peer `AND/OR/XOR`, while `s_C = -1.0`) drives `max_state Φ_4(PABC) == 0.0`, expels `C` from `top_ties` in `0/16` states across `3/3` quarantined rules, and restores `max_state Φ_4(PAB) > 0.50` in `3/3` rules.

## Controls

- **C1 (Peer permutation symmetry `A ↔ B`):** On all 6 control cells (`3 rules × {s_C = -1.0, 0.0}`, `ε = 0.01`), `max_state Φ_4` and all positive per-state `Φ_4` values match the unswapped cells within `1e-9` bits. Any discrepancies on negative-`Φ` states are logged in `results/pyphi_audit.json`.
- **C2 (All-free-rider null):** When `s_A = s_B = s_C = 0.0` (`ε = 0.01`), every subset of size `>= 2` has `max_state Φ_4 == 0.0` across all `3/3` rules.
- **C3 (Noise robustness at `ε = 0.10`):** At `ε = 0.10`, `s_C = 0.0` maintains `max_state Φ_4(PABC) == 0.0` in `3/3` rules while `s_C = -1.0` maintains `max_state Φ_4(PABC) > 0.05` in `3/3` rules.

## Mandatory PyPhi Upstream Issue Audit Plan

During the run, we will instrument and audit PyPhi (`b78d0e342`) specifically on:
1. Anti-correlated / inverted-logic TPMs (`NOT` / `XNOR` / `XOR` under stochastic noise `ε ∈ {0.0, 0.01, 0.10}`).
2. Negative `φ_s` (`sia.phi < 0`) rates across cooperative vs. sabotage regimes and whether negative-`Φ` short-circuiting breaks `A ↔ B` permutation symmetry or `s = +1 ↔ -1` parity symmetry.
3. Silent partition-symmetry ties in `maximal_complex()` and `sia.system_state` ties.
4. `StateUnreachableError` behavior at `ε = 0.0` (including multiprocessing pickle behavior and `VALIDATE_SUBSYSTEM_STATES`).

All audit findings with exact file/line references and minimal reproducers will be saved to `results/pyphi_audit.json` and summarized in `FINDINGS.md`.
