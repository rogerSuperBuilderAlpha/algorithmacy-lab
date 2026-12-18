# algorithmic_recourse_contestability_n4 — Pre-Registered Hypotheses

**Registered before running any experiment.**

## Question

When an algorithmic decision system adds a formal "right to explanation / appeal" (an Ombudsman or Appeals channel `O`), does that actually re-integrate the Applicant `A` into the system's maximal integrated complex, or do `A` and `O` remain decorative sinks unless `O` has binding authority `alpha` to rewrite Platform `P`'s decision rule and `A` has effective recourse feedback `r`?

## Model (Fixed)

Four binary nodes `(P, A, O, G)` (indices `0, 1, 2, 3`):

- `P` (0): **Platform / Decision-maker**
- `A` (1): **Applicant**
- `O` (2): **Appeals / Ombudsman**
- `G` (3): **Policy / Ground-truth**

For each decision/aggregation rule `rule in {AND, XOR, MAJ}`, appeal overturn authority `alpha in {0.0, 0.25, 0.5, 0.75, 1.0}`, recourse feedback `r in {0.0, 0.25, 0.5, 0.75, 1.0}`, and symmetric execution noise `eps`:

1. **Base platform decision `f_P(P, A, G)`**:
   - `AND`: `A & G`
   - `XOR`: `A ^ G`
   - `MAJ`: `1 if (P + A + G) >= 2 else 0`
2. **Platform `P` update (before noise)**:
   `p_raw(P' = 1 | P, A, O, G) = (1 - alpha) * f_P(P, A, G) + alpha * O`
3. **Applicant `A` update (before noise)**:
   `p_raw(A' = 1 | P, A, O, G) = (1 - r) * A + r * O`
4. **Ombudsman `O` update (before noise)**, adjudicating `(P, A, G)` under the same rule family:
   - `AND`: `P & A & G`
   - `XOR`: `P ^ A ^ G`
   - `MAJ`: `1 if (P + A + G) >= 2 else 0`
5. **Policy / Ground-truth `G` update (before noise)**:
   `p_raw(G' = 1 | P, A, O, G) = P`
6. **Symmetric execution noise `eps`** applied independently to every node `i`:
   `p(x_i' = 1) = (1 - eps) * p_raw_i + eps * (1 - p_raw_i)`

Exact connectivity matrix `cm` is inferred directly from the exact functional dependence of each node's TPM (i.e., `cm[i, j] = 1` iff node `j`'s conditional probability depends on node `i`).

### Design Grid

- **Main noisy grid**: `eps = 0.05`, `5 alpha x 5 r x 3 rules = 75 cells`.
- **Deterministic anchor**: `eps = 0.0`, `(alpha, r) in {(0.0, 0.0), (0.0, 1.0), (0.5, 0.5), (1.0, 0.0), (1.0, 1.0)}` x `3 rules = 15 cells`.
- **Instrument**: Exact IIT 4.0 `pyphi.new_big_phi.sia` (PyPhi 4.0 pinned at `b78d0e342`, `PRECISION = 13`, stub `graphillion` disclosed) evaluated across all 16 states and all 11 candidate subsystems of size `>= 2` per cell, identifying maximal complexes (with explicit tie tracking at tolerance `1e-9`), unique 4-node complex win rate, Applicant `A` inclusion rate, Ombudsman `O` inclusion rate, and `max(0, Phi_4)`.

### Controls

- **C1 (Decoupled Ombudsman `O`)**: Replace `O`'s TPM with constant `0.5` and zero `O`'s incoming/outgoing edges at `(alpha = 0.0, r = 0.0, eps = 0.05)` across all 3 rules. Must yield `0.0%` `O` inclusion and `Phi_4 = 0` on all 48 states.
- **C2 (Decoupled Applicant `A`)**: Replace `A`'s TPM with constant `0.5` and zero `A`'s incoming/outgoing edges at `(alpha = 0.5, r = 0.0, eps = 0.05)` across all 3 rules. Must yield `0.0%` `A` inclusion and `Phi_4 = 0` on all 48 states.
- **C3 (Node-relabeling invariance on positive states)**: Permute node indices `(P, A, O, G) -> (G, O, A, P)` at `(alpha = 0.5, r = 0.5, eps = 0.05)` across all 3 rules (48 states). All states with `sia.phi > 0` must match to `<= 1e-12`; any discrepancy on `sia.phi < 0` states is logged in the PyPhi upstream audit.

## Pre-Registered Falsifiable Hypotheses

- **H1 (Advisory appeal without overturn authority fails to integrate the 4-node system)**: At `alpha = 0.0, r > 0, eps = 0.05` (12 cells), the full 4-node system `{P, A, O, G}` wins as the unique maximal complex in fewer than `25%` of states overall, and mean `max(0, Phi_4)` is strictly lower than at full contestability `(alpha = 1.0, r = 1.0, eps = 0.05)` under all 3 rules (`AND`, `XOR`, `MAJ`).
- **H2 (Binding appeal without applicant recourse expels Applicant `A`)**: At `r = 0.0, alpha > 0, eps = 0.05` (12 cells), Applicant `A` has `0.0%` inclusion in any unique positive maximal complex and `Phi_4 = 0` on all states, while subsystems contained in `{P, O, G}` capture `100%` of positive-`Phi` states.
- **H3 (Full overturn authority beats partial authority under full recourse)**: At `r = 1.0, eps = 0.05`, mean `max(0, Phi_4)` at `alpha = 1.0` is strictly greater than mean `max(0, Phi_4)` at `alpha = 0.5` under all 3 rules (`AND`, `XOR`, `MAJ`).
- **H4 (Rule-family ordering of Applicant `A` inclusion under contestability)**: Across the high-contestability region `alpha >= 0.5, r >= 0.5, eps = 0.05` (9 cells per rule), mean Applicant `A` inclusion rate in maximal complexes strictly orders `XOR > MAJ > AND`.
- **H5 (Deterministic anchor preserves contestability advantage)**: At `eps = 0.0`, full contestability `(alpha = 1.0, r = 1.0)` achieves strictly higher mean `max(0, Phi_4)` than both advisory-only `(alpha = 0.0, r = 1.0)` and binding-no-recourse `(alpha = 1.0, r = 0.0)` under all 3 rules (`AND`, `XOR`, `MAJ`).
- **H6 (PyPhi 4.0 upstream audit)**: Running the study and targeted probes surfaces at least 3 distinct, empirically reproducible PyPhi 4.0 upstream issues (such as negative `sia.phi` / relabeling non-invariance, `Network(tpm, cm=None)` all-ones bypass slowdown/spurious values, `maximal_complex()` tie-dropping or `NullPhiStructure` ergonomics, or `infer_edge` / `PRECISION` sensitivity), each documented with exact source file/line numbers and minimal reproducers in `results/pyphi_audit.json`.

Every number in `FINDINGS.md` and the Substack post will trace directly to `study.py` output. Refutations will be reported plainly.
