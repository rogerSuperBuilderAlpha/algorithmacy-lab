# ai_newsroom_wire_factcheck_n4 — Pre-Registered Hypotheses

**Registered before running any experiment.**

## Question

In an AI-synthesized newsroom, an AI Synthesis / Wire Engine `A` aggregates other outlets' copy and the public's reactions, and the Journalist/Editor `E` increasingly relies on that aggregate instead of the Primary Source/Witness `W`. Does high AI-aggregation reliance (`s`) create a self-referential `{E, A}` or `{A, R}` synthetic-content loop that severs the primary witness `W` from the Reader/Public `R`, and does direct source-to-reader access plus editorial verification (`v`) bring `W` back into a whole-newsroom `{W, E, A, R}` complex, or does it only create a `{W, R}` / `{W, E}` verification dyad that bypasses the newsroom?

## Model (Fixed)

Four binary nodes `(W, E, A, R)` (indices `0, 1, 2, 3`):

- `W` (0): **Primary Source / Witness**
- `E` (1): **Journalist / Editor**
- `A` (2): **AI Synthesis / Wire Engine**
- `R` (3): **Reader / Public**

Two design parameters:

- `s` in `[0, 1]`: **AI-aggregation reliance** — strength with which the editor writes from the AI/wire aggregate instead of the witness, and with which the AI engine aggregates reader reactions and published copy instead of the witness.
- `v` in `[0, 1]`: **direct source-to-reader access & editorial verification** — strength of the direct channel `W <-> R` and `W <-> E` through which the witness is checked and consulted.

For each update rule `rule in {AND, XOR, MAJ}`, `s`, `v`, and symmetric execution noise `eps`:

1. **Update rule `f(x, y, z)`**:
   - `AND`: `x & y & z`
   - `XOR`: `x ^ y ^ z`
   - `MAJ`: `1 if (x + y + z) >= 2 else 0`
2. **Journalist/Editor `E`** (reads Witness `W` and AI engine `A`, with self-memory `E`):
   `p_raw(E' = 1) = (1 - s * (1 - v)) * f(W, A, E) + s * (1 - v) * A`
   (as `s -> 1` with `v = 0`, the editor rewrites the story from the AI aggregate; verification `v -> 1` restores the witness as the editor's input).
3. **AI Synthesis/Wire Engine `A`** (reads Editor `E`, Witness `W` or Reader `R`, with self-memory `A`):
   `p_raw(A' = 1) = (1 - s) * f(W, E, A) + s * f(R, E, A)`
   (as `s -> 1`, the engine aggregates reader reactions and published copy, closing the `E <-> A` and `A <-> R` loops).
4. **Reader/Public `R`** (reads Editor `E` and AI engine `A`, or Witness `W` through direct access):
   `p_raw(R' = 1) = (1 - v) * f(E, A, R) + v * f(W, E, R)`
   (as `v -> 1`, the reader checks the primary source directly).
5. **Witness `W`** (consulted by Editor `E` and Reader `R` only through verification / direct access):
   `p_raw(W' = 1) = (1 - v) * W + v * f(E, R, W)`
   (at `v = 0` the witness is an unconsulted source with self-memory only).
6. **Symmetric execution noise `eps`** applied independently to every node `i`:
   `p(x_i' = 1) = (1 - eps) * p_raw_i + eps * (1 - p_raw_i)`

Exact connectivity matrix `cm` is inferred from the exact functional dependence of each node's TPM (`cm[i, j] = 1` iff node `j`'s conditional probability depends on node `i`, tolerance `1e-12`).

### Design Grid

- **Main grid**: `eps = 0.05`, `s in {0.0, 0.25, 0.5, 0.75, 1.0}` x `v in {0.0, 0.25, 0.5, 0.75, 1.0}` x `3 rules = 75 cells`.
- **Noise sweep**: `eps in {0.01, 0.15, 0.30, 0.50}` at `(s, v) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}` x `3 rules = 60 cells`.
- **Deterministic anchor**: `eps = 0.0` at the same 5 `(s, v)` corners x `3 rules = 15 cells`.
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia` (PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed) on all 16 states and all 11 candidate subsystems of size `>= 2` per cell. For every reachable state, the maximal complex is the subsystem with the largest `max(0, sia.phi)`; ties within `1e-9` are tracked explicitly. Reported per cell: unique 4-node win rate, any 4-node win rate, Witness `W` inclusion rate (unique and any maximal complex), Reader `R` inclusion rate (any maximal complex), share of positive states whose maximal complexes all exclude `W` and lie inside `{E, A, R}`, share whose unique winner is `{E, A}`, `{A, R}` or `{E, A, R}`, share whose unique winner is `{W, E}` or `{W, R}`, and mean `max(0, Phi_4)`. Rates are over reachable states unless stated.

### Controls

- **C1 (W-decoupled control)**: Set `W`'s TPM to constant `0.5` and marginalize `W` out of `E`'s, `A`'s and `R`'s inputs at `(s = 0.0, v = 0.5, eps = 0.05)` across all 3 rules. Must yield `0.0%` `W` inclusion and `Phi_4 = 0` on all states.
- **C2 (Node-relabeling invariance on untied positive states)**: Permute node indices `(W, E, A, R) -> (R, A, E, W)` at `(s = 0.5, v = 0.5, eps = 0.05)` across all 3 rules. All states with `sia.phi > 0` and no cause/effect `system_state` tie must match to `<= 1e-12`; discrepancies elsewhere are logged in the PyPhi audit.
- **C3 (High-noise collapse at eps = 0.50)**: At `eps = 0.50` and `(s, v) in {(0, 0), (1, 0), (0, 1), (1, 1)}` across all 3 rules, every TPM entry is `0.5`, so `Phi = 0` for every subsystem and the share of states with any positive maximal complex must be `0.0%`.

## Pre-Registered Falsifiable Hypotheses

- **H1 (High AI aggregation severs the witness into a synthetic {E, A, R} loop)**: At `v = 0.0, s >= 0.5, eps = 0.05` (9 cells), Witness `W` is included in a maximal complex in `0.0%` of reachable states, and among positive states at least `50%` overall have all their maximal complexes inside `{E, A, R}` (i.e., the positive states are not empty).
- **H2 (Sharp threshold in s for witness expulsion)**: At `v = 0.0, eps = 0.05`, for each rule, `W` inclusion is `> 0` at `s = 0.0`, and there is a single adjacent step in `s` at which `W` inclusion falls to `0.0%` and stays `0.0%` for all larger `s`.
- **H3 (Verification restores W and the whole newsroom rather than disintermediating into {W, R} / {W, E})**: At `s = 1.0, eps = 0.05`, for each rule, `W` inclusion at `v = 1.0` is strictly greater than at `v = 0.0`, and the unique 4-node `{W, E, A, R}` win rate at `v = 1.0` is strictly greater than the combined unique `{W, E}` + `{W, R}` win rate.
- **H4 (XOR resists synthetic-loop exclusion better than AND/MAJ)**: Across the aggregation region `s >= 0.5, v <= 0.25, eps = 0.05`, mean `W` inclusion strictly orders `XOR > MAJ` and `XOR > AND`.
- **H5 (Noise robustness and monotonicity)**: At `(s = 1.0, v = 0.0)`, `W` inclusion is `0.0%` at every `eps in {0.01, 0.05, 0.15, 0.30}` for all 3 rules; at `(s = 1.0, v = 1.0)`, `W` inclusion is strictly greater than at `(s = 1.0, v = 0.0)` at every `eps in {0.01, 0.05, 0.15, 0.30}` for all 3 rules; and at each of the 5 `(s, v)` corners under each rule, mean `max(0, Phi_4)` is non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` (tolerance `1e-9`).
- **H6 (PyPhi 4.0 upstream audit)**: Running the study and targeted probes surfaces at least 3 distinct, empirically reproducible PyPhi 4.0 upstream issues (e.g., negative `sia.phi` / relabeling non-invariance, `Network(tpm, cm=None)` all-ones slowdown, `maximal_complex()` tie-dropping or `NullPhiStructure`, `infer_edge` ghost-edge slowdown, `PRECISION` sensitivity), each documented with exact source file/line numbers and minimal reproducers in `results/pyphi_audit.json`.

Every number in `FINDINGS.md` and the Substack post will trace directly to `study.py` output. Refutations will be reported plainly.
