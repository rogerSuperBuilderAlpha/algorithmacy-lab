# hospital_triage_bed_allocation_ai_n4 — Pre-Registered Hypotheses

**Registered before running any experiment.**

- **Study path**: `org_frontier/studies/hospital_triage_bed_allocation_ai_n4`
- **Branch**: `study/dec18-hospital-triage-n4`
- **Date**: 2026-12-18
- **Engine**: Exact IIT 4.0 via PyPhi 4.0 pinned at `b78d0e342` (`PRECISION = 13`, stub `graphillion` disclosed; it is not used by whole-system `sia`)

## Question

A hospital emergency department under surge congestion rations beds. A Triage/Acuity Algorithm `A` scores the Patient `P` and passes the score to a Bed-Capacity Manager `B`, and under capacity pressure the algorithm and the bed manager increasingly write each other (throughput gatekeeping: acuity is set by bed availability, and bed release is set by the acuity pipeline). Does high surge capacity pressure (`k`) produce `{A, B}` throughput-management capture that decouples the Patient `P` and the ER Clinician `C` from the system's maximal integrated complex? Does clinician override / direct bedside patient–clinician feedback (`o`) restore whole-ER 4-node integration, or does it only split the ER into a bedside dyad `{P, C}` and a throughput dyad `{A, B}`?

This study models *resource rationing* under surge congestion. It is distinct from `clinical_ai_diagnostic_triad_n4`, which models diagnostic decision support, alert fatigue, and the electronic health record.

## Model (Fixed)

Four binary nodes `(P, C, A, B)` (indices `0, 1, 2, 3`):

- `P` (0): **Patient** — bedside clinical state / need for admission
- `C` (1): **ER Clinician** — bedside assessment and admission decision
- `A` (2): **Triage/Acuity Algorithm** — automated acuity score used for bed assignment
- `B` (3): **Bed-Capacity Manager** — bed availability / throughput state

Two design parameters:

- `k` in `[0, 1]`: **capacity pressure / algorithmic bed-gatekeeping** — strength of the surge loop in which the acuity score and the bed-capacity state write each other.
- `o` in `[0, 1]`: **clinician override / direct bedside patient–clinician feedback** — strength of the direct bedside channel `P <-> C` and of the clinician's reliance on the patient rather than on the algorithm and bed board.

For each update rule `rule in {AND, XOR, MAJ}`, `k`, `o`, and symmetric execution noise `eps`:

1. **Update rule `f(x, y, z)`**:
   - `AND`: `x & y & z`
   - `XOR`: `x ^ y ^ z`
   - `MAJ`: `1 if (x + y + z) >= 2 else 0`
2. **Triage/Acuity Algorithm `A`** (reads Patient `P` and Clinician `C`, with self-memory `A`):
   `p_raw(A' = 1) = (1 - k) * f(P, C, A) + k * B`
   (as `k -> 1`, the acuity score is set by bed availability instead of the patient and clinician).
3. **Bed-Capacity Manager `B`** (reads Algorithm `A` and Clinician `C`, with self-memory `B`):
   `p_raw(B' = 1) = (1 - k) * f(A, C, B) + k * A`
   (as `k -> 1`, bed release follows the acuity pipeline instead of the clinician, closing `A <-> B`).
4. **ER Clinician `C`** (reads Algorithm `A`, Bed board `B`, and Patient `P`):
   `p_raw(C' = 1) = (1 - o) * f(A, B, C) + o * P`
   (as `o -> 1`, the clinician decides from the bedside patient instead of the algorithm and bed board).
5. **Patient `P`** (reads Clinician `C` only through bedside feedback):
   `p_raw(P' = 1) = (1 - o) * P + o * C`
   (at `o = 0` the patient has no feedback channel and keeps self-memory only).
6. **Symmetric execution noise `eps`** applied independently to every node `i`:
   `p(x_i' = 1) = (1 - eps) * p_raw_i + eps * (1 - p_raw_i)`

Exact connectivity matrix `cm` is inferred from the exact functional dependence of each node's TPM (`cm[i, j] = 1` iff node `j`'s conditional probability depends on node `i`, tolerance `1e-12`).

### Design Grid

- **Main grid**: `eps = 0.05`, `k in {0.0, 0.25, 0.5, 0.75, 1.0}` x `o in {0.0, 0.25, 0.5, 0.75, 1.0}` x `3 rules = 75 cells`.
- **Noise sweep**: `eps in {0.01, 0.15, 0.30, 0.50}` at `(k, o) in {(0, 0), (1, 0), (0, 1), (1, 1), (0.5, 0.5)}` x `3 rules = 60 cells` (`eps = 0.05` taken from the main grid).
- **Deterministic anchor**: `eps = 0.0` at the same 5 `(k, o)` corners x `3 rules = 15 cells`.
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia` on all 16 states and all 11 candidate subsystems of size `>= 2` per cell. For every reachable state, the maximal complex is the subsystem with the largest `max(0, sia.phi)`; ties within `1e-9` are tracked explicitly. Reported per cell: unique and any 4-node win rate; Patient `P` and Clinician `C` inclusion rates (unique and any maximal complex); share of positive states whose maximal complexes all exclude both `P` and `C` and lie inside `{A, B}` (`{A, B}` capture); share whose unique winner is `{P, C}`; combined `P`-or-`C` inclusion; and mean `max(0, Phi_4)`. Rates are over reachable states unless stated.

### Controls

- **C1 (P-decoupled control)**: Set `P`'s TPM to constant `0.5` and marginalize `P` out of `A`'s and `C`'s inputs at `(k = 0.0, o = 0.5, eps = 0.05)` across all 3 rules. Must yield `0.0%` `P` inclusion and `Phi_4 = 0` on all states.
- **C2 (Node-relabeling invariance on untied positive states)**: Permute node indices `(P, C, A, B) -> (B, A, C, P)` at `(k = 0.5, o = 0.5, eps = 0.05)` across all 3 rules. All states with `sia.phi > 0` and no cause/effect `system_state` tie must match to `<= 1e-12`; discrepancies elsewhere are logged in the PyPhi audit.
- **C3 (High-noise collapse at eps = 0.50)**: At `eps = 0.50` and `(k, o) in {(0, 0), (1, 0), (0, 1), (1, 1)}` across all 3 rules, every TPM entry is `0.5`, so the share of states with any positive maximal complex must be `0.0%`.

## Pre-Registered Falsifiable Hypotheses

- **H1 (Surge gatekeeping capture by `{A, B}` decouples `P` and `C`)**: At `o = 0.0, k >= 0.5, eps = 0.05` (9 cells), combined `P`-or-`C` inclusion in any maximal complex is `0.0%` of reachable states, and among positive states at least `50%` overall have all their maximal complexes equal to `{A, B}` (i.e., the positive states are not empty).
- **H2 (Threshold in `k` for bedside expulsion)**: At `o = 0.0, eps = 0.05`, for each rule, combined `P`-or-`C` inclusion is `> 0` at `k = 0.0`, and there is an adjacent step in `k` at which it falls to `0.0%` and stays `0.0%` for all larger `k`.
- **H3 (Clinician override restores whole-ER integration rather than splitting into `{P, C}` vs `{A, B}`)**: At `k = 1.0, eps = 0.05`, for each rule, combined `P`-or-`C` inclusion at `o = 1.0` is strictly greater than at `o = 0.0`, and the unique 4-node `{P, C, A, B}` win rate at `o = 1.0` is strictly greater than the unique `{P, C}` win rate.
- **H4 (Rule ordering of whole-ER integration)**: Across the main grid (`eps = 0.05`, 25 cells per rule), mean `max(0, Phi_4)` strictly orders `XOR > AND > MAJ`.
- **H5 (Noise monotonicity)**: For each rule and each of the 5 `(k, o)` corners, mean `max(0, Phi_4)` is non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` (18 rule-corner sweeps).
- **H6 (PyPhi 4.0 upstream audit)**: Running the study and targeted probes surfaces at least 3 distinct, empirically reproducible PyPhi 4.0 upstream issues (e.g., negative `sia.phi` / relabeling non-invariance, `Network(tpm, cm=None)` all-ones slowdown, `maximal_complex()` tie-dropping or `NullPhiStructure`, `infer_edge` ghost-edge slowdown, `PRECISION` sensitivity), each documented with exact source file/line numbers and minimal reproducers in `results/pyphi_audit.json`.

Every number in `FINDINGS.md` and the Substack post will trace directly to `study.py` output. Refutations will be reported plainly.
