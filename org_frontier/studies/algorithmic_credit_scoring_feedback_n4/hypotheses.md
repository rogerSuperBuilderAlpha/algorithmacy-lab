# algorithmic_credit_scoring_feedback_n4 — Pre-Registered Hypotheses

**Registered before running any experiment.**

## Question

In algorithmic credit underwriting, a Credit Scoring Model `S` and a Credit Bureau / Repayment History `R` feed each other (`S -> L -> R -> S` and `S <-> R`): a low score produces a denial or worse terms, which produces a worse repayment record, which produces a lower score. Does this self-fulfilling bureau feedback loop (`beta`) expel the Applicant `A` from the system's maximal integrated complex, and does adverse-action transparency with a dispute channel (`tau`) bring `A` back into a 4-node `{A, S, L, R}` complex, or does it only create an `{A, L}` / `{A, R}` dispute dyad that bypasses the scoring model?

## Model (Fixed)

Four binary nodes `(A, S, L, R)` (indices `0, 1, 2, 3`):

- `A` (0): **Applicant**
- `S` (1): **Credit Scoring Model**
- `L` (2): **Lender**
- `R` (3): **Credit Bureau / Repayment History**

Two design parameters:

- `beta` in `[0, 1]`: **bureau feedback opacity / lock-in** — strength of the self-fulfilling loop in which the score and the bureau record write each other.
- `tau` in `[0, 1]`: **adverse-action transparency & contestation** — strength of the direct dispute/remediation channel `A <-> L` and `A <-> R`.

For each underwriting/update rule `rule in {AND, XOR, MAJ}`, `beta`, `tau`, and symmetric execution noise `eps`:

1. **Underwriting rule `f(x, y, z)`** evaluated on the Lender's two inputs and the node itself:
   - `AND`: `x & y & z`
   - `XOR`: `x ^ y ^ z`
   - `MAJ`: `1 if (x + y + z) >= 2 else 0`
2. **Credit Scoring Model `S`** (reads Applicant `A` and Bureau `R`, with self-memory `S`):
   `p_raw(S' = 1) = (1 - beta) * f(A, R, S) + beta * R`
   (as `beta -> 1`, the score is rewritten by the bureau record instead of the applicant).
3. **Lender `L`** (reads Scoring Model `S` and Applicant `A`, with self-memory `L`):
   `p_raw(L' = 1) = (1 - tau) * f(S, S, L) + tau * A`
   (as `tau -> 1`, the lender decides on the applicant directly through the dispute channel).
4. **Credit Bureau `R`** (reads Lender `L` and Scoring Model `S`, with self-memory `R`):
   `p_raw(R' = 1) = (1 - beta) * f(L, L, R) + beta * S`
   (as `beta -> 1`, the bureau record is rewritten by the score, closing `S <-> R`).
5. **Applicant `A`** (reads Lender `L` and Bureau `R` only through the transparency/dispute channel):
   `p_raw(A' = 1) = (1 - tau) * A + tau * f(L, R, A)`
   (at `tau = 0` the applicant is an unobserved source with self-memory only).
6. **Symmetric execution noise `eps`** applied independently to every node `i`:
   `p(x_i' = 1) = (1 - eps) * p_raw_i + eps * (1 - p_raw_i)`

Exact connectivity matrix `cm` is inferred from the exact functional dependence of each node's TPM (`cm[i, j] = 1` iff node `j`'s conditional probability depends on node `i`, tolerance `1e-12`).

### Design Grid

- **Main grid**: `eps = 0.05`, `beta in {0.0, 0.25, 0.5, 0.75, 1.0}` x `tau in {0.0, 0.25, 0.5, 0.75, 1.0}` x `3 rules = 75 cells`.
- **Noise sweep**: `eps in {0.01, 0.15, 0.30, 0.50}` at `(beta, tau) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}` x `3 rules = 60 cells`.
- **Deterministic anchor**: `eps = 0.0` at the same 5 `(beta, tau)` corners x `3 rules = 15 cells`.
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia` (PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed) on all 16 states and all 11 candidate subsystems of size `>= 2` per cell. For every reachable state, the maximal complex is the subsystem with the largest `max(0, sia.phi)`; ties within `1e-9` are tracked explicitly. Reported per cell: unique 4-node win rate, any 4-node win rate, Applicant `A` inclusion rate (unique and any maximal complex), share of positive states whose maximal complexes all exclude `A` and lie inside `{S, L, R}`, share whose unique winner is `{S, R}` or `{L, S, R}`, share whose unique winner is `{A, L}` or `{A, R}`, and mean `max(0, Phi_4)`. Rates are over reachable states unless stated.

### Controls

- **C1 (A-decoupled control)**: Set `A`'s TPM to constant `0.5` and marginalize `A` out of `S`'s and `L`'s inputs at `(beta = 0.0, tau = 0.5, eps = 0.05)` across all 3 rules. Must yield `0.0%` `A` inclusion and `Phi_4 = 0` on all states.
- **C2 (Node-relabeling invariance on untied positive states)**: Permute node indices `(A, S, L, R) -> (R, L, S, A)` at `(beta = 0.5, tau = 0.5, eps = 0.05)` across all 3 rules. All states with `sia.phi > 0` and no cause/effect `system_state` tie must match to `<= 1e-12`; discrepancies elsewhere are logged in the PyPhi audit.
- **C3 (High-noise collapse at eps = 0.50)**: At `eps = 0.50` and `(beta, tau) in {(0, 0), (1, 0), (0, 1), (1, 1)}` across all 3 rules, every TPM entry is `0.5`, so `Phi = 0` for every subsystem and the share of states with any positive maximal complex must be `0.0%`.
- **C4 (Opaque-loop structure check)**: At `(beta = 1.0, tau = 0.0)`, the inferred `cm` must have no edge into or out of `A` other than `A`'s self-loop, so `A` cannot be in any irreducible complex.

## Pre-Registered Falsifiable Hypotheses

- **H1 (Opaque bureau-scoring loops exclude the Applicant)**: At `tau = 0.0, beta >= 0.5, eps = 0.05` (9 cells), Applicant `A` is included in a maximal complex in `0.0%` of reachable states, and among positive states at least `50%` overall have all their maximal complexes inside `{S, L, R}` (i.e., the positive states are not empty).
- **H2 (Sharp threshold in beta for Applicant expulsion)**: At `tau = 0.0, eps = 0.05`, for each rule, `A` inclusion is `> 0` at `beta = 0.0`, and there is a single adjacent step in `beta` (from `0.0` to `0.25`) at which `A` inclusion falls to `0.0%` and stays `0.0%` for all larger `beta`.
- **H3 (Transparency & contestation rescues A and restores the 4-node system rather than disintermediating into {A, L})**: At `beta = 1.0, eps = 0.05`, for each rule, `A` inclusion at `tau = 1.0` is strictly greater than at `tau = 0.0`, and the unique 4-node `{A, S, L, R}` win rate at `tau = 1.0` is strictly greater than the combined unique `{A, L}` + `{A, R}` win rate.
- **H4 (XOR resists feedback lock-in better than AND/MAJ)**: Across the lock-in region `beta >= 0.5, tau <= 0.25, eps = 0.05`, mean `A` inclusion strictly orders `XOR > MAJ` and `XOR > AND`.
- **H5 (Noise robustness)**: At `(beta = 1.0, tau = 0.0)`, `A` inclusion is `0.0%` at every `eps in {0.01, 0.05, 0.15, 0.30}` for all 3 rules; and at `(beta = 1.0, tau = 1.0)`, `A` inclusion is strictly greater than at `(beta = 1.0, tau = 0.0)` at every `eps in {0.01, 0.05, 0.15, 0.30}` for all 3 rules.
- **H6 (PyPhi 4.0 upstream audit)**: Running the study and targeted probes surfaces at least 3 distinct, empirically reproducible PyPhi 4.0 upstream issues (e.g., negative `sia.phi` / relabeling non-invariance, `Network(tpm, cm=None)` all-ones slowdown, `maximal_complex()` tie-dropping or `NullPhiStructure`, `infer_edge` ghost-edge slowdown, `PRECISION` sensitivity), each documented with exact source file/line numbers and minimal reproducers in `results/pyphi_audit.json`.

Every number in `FINDINGS.md` and the Substack post will trace directly to `study.py` output. Refutations will be reported plainly.
