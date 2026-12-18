# Pre-Registered Hypotheses: Automated Public Benefits Eligibility & Fair-Hearing Triad (n = 4)

- **Study slug**: `algorithmic_welfare_benefits_eligibility_n4`
- **Branch**: `study/dec18-welfare-eligibility-n4`
- **Pre-registration date**: 2026-12-18 (committed prior to running any PyPhi experiments)
- **Instrument**: Exact IIT 4.0 via pinned PyPhi (`b78d0e342`) on `/workspace/obgs-venv/bin/python` (Python 3.13.5; `site-packages/pyphi` SHA-256 across all 77 `.py` files: `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`; unused `graphillion.py` stub present in `site-packages`, never invoked by whole-system `sia`).

## 1. Domain & Formal Model

We model an automated public-benefits eligibility determination and statutory fair-hearing system as a 4-node binary causal network `X = (C, W, E, B)`:

- **`C` (node 0, Claimant / Citizen)**: submits eligibility documentation, responds to notices, and exercises statutory appeal rights.
- **`W` (node 1, Human Caseworker)**: reviews claimant circumstances, exercises administrative discretion, and executes remands.
- **`E` (node 2, Automated Eligibility Engine)**: algorithmic eligibility scoring and automated denial/routing engine.
- **`B` (node 3, Appeals / Audit Board)**: administrative law judge / fair-hearing review board overseeing determinations and issuing binding remands.

### 1.1 Logic Rules

For any nonempty binary input tuple `u = (u_1, ..., u_k)`, the base deterministic gate `G_rule(u)` is:
- **`AND`**: `1` if all `u_j = 1`, else `0`.
- **`XOR`**: `(sum_j u_j) mod 2`.
- **`MAJ`**: `1` if `sum_j u_j >= (k + 1) // 2`, else `0` (identity for `k = 1`, inclusive `OR` for `k = 2`, strict majority `>= 2` for `k = 3`, ensuring `AND`, `XOR`, and `MAJ` are strictly distinct for all `k >= 2`).

With channel noise `eps in [0, 0.5]`, define `eta(b, eps) = 1 - eps` if `b = 1` else `eps`.

### 1.2 Parameterized State-by-Node TPM

Let `d in {0.0, 0.25, 0.50, 0.75, 1.0}` denote **automated denial/routing delegation** and `h in {0.0, 0.25, 0.50, 0.75, 1.0}` denote **statutory fair-hearing appeal coupling**. Given state `x = (C, W, E, B)`, the four nodes update conditionally independently with:

- `P(C' = 1 | x) = (1 - d)(1 - h) eta(G(C, W)) + (1 - d)h eta(G(C, W, B)) + d(1 - h) eta(G(C, E)) + d h eta(G(C, E, B))`
- `P(W' = 1 | x) = (1 - d)(1 - h) eta(G(C, W, E)) + (1 - d)h eta(G(C, W, B)) + d(1 - h) eta(G(W, E)) + d h eta(G(W, E, B))`
- `P(E' = 1 | x) = (1 - d)(1 - h) eta(G(C, W, E)) + (1 - d)h eta(G(W, E, B)) + d(1 - h) eta(G(E, B)) + d h eta(G(E, B))`
- `P(B' = 1 | x) = (1 - d)(1 - h) eta(G(W, B)) + (1 - d)h eta(G(C, W, B)) + d(1 - h) eta(G(E, B)) + d h eta(G(C, W, E))`

The connectivity matrix `cm` is set to the exact nonzero causal-support mask of the resulting TPM (no artificial ghost edges in the main sweep).

### 1.3 Experimental Design & Controls

- **Main sweep**: `5 (d) x 5 (h) x 3 (rule) = 75` cells at `eps = 0.05`, all 16 states per cell, evaluating exact IIT 4.0 `sia` on all 11 multi-node subsets (`|S| >= 2`) per state (plus exact `maximal_complex` comparisons in the PyPhi audit).
- **Noise sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` across 4 anchor regimes `(d, h) in {(0, 0), (1, 0), (0.5, 0.5), (1, 1)}` and 3 rules (60 cells total, 48 distinct from the main grid).
- **Deterministic anchors**: `eps = 0.0` at 5 anchor regimes `{(0, 0), (1, 0), (0, 1), (0.5, 0.5), (1, 1)}` x 3 rules (15 cells).
- **Controls**:
  - **C1 (`C` decoupled)**: `C` follows an independent noisy self-loop `eta(C, eps)` and is removed from all other nodes' inputs; verify `0.0%` `C` inclusion in all multi-node winning complexes and `max |Phi_4| == 0.0`.
  - **C2 (Node relabeling invariance)**: permute node indices `(C, W, E, B) -> (E, C, B, W)` on representative positive-state cells across all 3 rules; verify `Phi_4` invariance within `1e-9` and set-of-winners invariance (logging any `maximal_complex()` tie-order divergence in the PyPhi audit).
  - **C3 (`eps = 0.50` collapse)**: verify `max |Phi_S| == 0.0` across all subsets, states, and rules at `eps = 0.50`.

## 2. Pre-Registered Falsifiable Hypotheses

- **H1 (Automated Delegation Expulsion without Fair Hearing)**: At `(d = 1.0, h = 0.0, eps = 0.05)`, both `C` and `W` have `0.0%` inclusion in winning multi-node complexes across all positive states in all three rules (`AND`, `XOR`, `MAJ`), and `{E, B}` is the unique winning complex on `100.0%` of positive states in all three rules.
- **H2 (Statutory Fair Hearing Restores Claimant Inclusion under Full Delegation)**: At `d = 1.0, eps = 0.05`, raising fair-hearing coupling from `h = 0.0` to `h = 1.0` raises claimant `C` inclusion in winning complexes from `0.0%` to at least `50.0%` of positive states in every rule (`AND`, `XOR`, `MAJ`).
- **H3 (Full 4-Node Re-Integration at `(d = 1.0, h = 1.0)`)**: At `(d = 1.0, h = 1.0, eps = 0.05)`, where all four nodes are strongly connected, the full 4-node system `{C, W, E, B}` is the unique winning complex on at least `25.0%` of positive states in at least two of the three rules.
- **H4 (Logic-Rule Ordering of Whole-System Integration `Phi_4`)**: Across the 75-cell main grid (`eps = 0.05`), mean clamped whole-system `Phi_4 = max(0, sia.phi)` strictly satisfies `XOR > AND > MAJ`.
- **H5 (Monotonic Noise Decay)**: Across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` pooled over the 4 noise-sweep anchor regimes, mean clamped `Phi_4` decreases monotonically with `eps` for every rule (`AND`, `XOR`, `MAJ`) and equals `0.0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 Upstream Audit)**: Auditing pinned PyPhi 4.0 (`b78d0e342`) during this study empirically reproduces at least 5 distinct upstream bugs, numerical anomalies, or performance/ergonomics defects with exact `file:line` citations and minimal reproducers logged in `results/pyphi_audit.json`.
