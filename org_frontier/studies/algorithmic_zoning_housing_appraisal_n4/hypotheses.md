# Pre-Registered Hypotheses: Algorithmic Zoning & Housing Appraisal AVM Triad (n = 4)

- **Study slug**: `algorithmic_zoning_housing_appraisal_n4`
- **Branch**: `study/dec18-housing-appraisal-n4`
- **Date**: 2026-12-18
- **Status**: Pre-registered BEFORE any PyPhi execution (Commit 1)

## 1. Domain & Formal Model

We model an `n = 4` algorithmic mortgage underwriting and housing appraisal system using exact Integrated Information Theory (IIT 4.0) via PyPhi (pinned commit `b78d0e342`, Python 3.13, `/workspace/obgs-venv/bin/python`; unused `graphillion` stub present in site-packages and disclosed).

### Nodes
- `0: B` — **Buyer / Homeowner** (property condition, neighborhood evidence, appeal initiation)
- `1: L` — **Local Human Appraiser** (on-site inspection, local comparables, Reconsideration-of-Value audit)
- `2: A` — **AVM / Automated Pricing Algorithm** (automated valuation model coupled to lender underwriting)
- `3: M` — **Mortgage Lender / Underwriter** (collateral approval, appraisal-waiver policy, ROV adjudication)

### Control Parameters
- **AVM automation / appraisal-waiver delegation**: `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`
- **Formal Reconsideration-of-Value (ROV) / local appeal channel**: `r ∈ {0.0, 0.25, 0.50, 0.75, 1.0}`
- **Logic rules**: `rule ∈ {AND, XOR, MAJ}`
  - 2-input gate `g_2(x, y; self)`: `AND = x * y`, `XOR = x ^ y`, `MAJ = 1[x + y + self >= 2]`
  - 3-input gate `g_3(x, y, z)`: `AND = x * y * z`, `XOR = x ^ y ^ z`, `MAJ = 1[x + y + z >= 2]`
- **Symmetric bit-flip noise**: `eps = 0.05` for the 75-cell main grid (`5 × 5 × 3`), plus noise sweeps `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` and deterministic anchors (`eps = 0.0`).

### Mechanism Equations
For binary state `s = (B, L, A, M) ∈ {0, 1}^4`, each node's conditional update probability is
`P_i(1 | s) = (1 - 2 * eps) * q_i(s) + eps`, where:

- `q_B(s) = (1 - a * (1 - r)) * g_2(L, M; B) + a * (1 - r) * M`
- `q_L(s) = (1 - a) * g_2(B, M; L) + a * (1 - r) * L + a * r * g_2(B, A; L)`
- `q_A(s) = (1 - a) * g_2(L, M; A) + a * (1 - r) * M + a * r * g_2(L, M; A)`
- `q_M(s) = (1 - a) * g_2(B, L; M) + a * (1 - r) * A + a * r * g_3(B, L, A)`

The connectivity matrix `cm` is constructed directly from the exact nonzero causal dependencies of the 2D state-by-node TPM (`abs(P_i(1 | s_{j=1}) - P_i(1 | s_{j=0})) > 0`).

### Controls
- **C1 (Decoupled `B/L` control)**: `B` and `L` are causally decoupled from `{A, M}` (zero cross-block edges). Exact whole-system `Φ_4 = 0.0` on all 16 states across all 3 rules.
- **C2 (Node relabeling invariance)**: Reversing node order `(B, L, A, M) -> (M, A, L, B)` on representative cells (`(a=0.50, r=0.50)` and `(a=1.0, r=1.0)`, all 3 rules) preserves `Φ_4` and winning-complex `Φ` within `1e-6` on all positive states.
- **C3 (Maximum-entropy noise collapse)**: At `eps = 0.50`, `P_i(1 | s) = 0.5` identically, yielding `Φ_4 = 0.0` on all 16 states across all 3 rules.

## 2. Pre-Registered Falsifiable Hypotheses

- **H1 (AVM-waiver exclusion of human appraisal)**: At full AVM delegation with no ROV appeal (`a = 1.0, r = 0.0`), the automated dyad `{A, M}` is the unique winning complex on `100%` of positive-`Φ` states across all three rules (`AND`, `XOR`, `MAJ`), while Local Appraiser `L` and Buyer `B` both have `0.0%` winning-complex inclusion.
- **H2 (ROV re-integration & rule divergence)**: At full AVM delegation with full formal ROV appeals (`a = 1.0, r = 1.0`), `B` and `L` inclusion each exceed `50%` of positive states in every rule, and unique 4-node `{B, L, A, M}` wins exceed `25%` of positive states under `XOR`, whereas `MAJ` remains below `25%` unique 4-node wins.
- **H3 (Logic-rule ordering of whole-system integration)**: Across the 75-cell main grid (`eps = 0.05`), mean clamped whole-system `Φ_4` satisfies `XOR > AND > MAJ`.
- **H4 (Monotonicity of appraiser expulsion without ROV)**: Along `r = 0.0`, Local Appraiser `L`'s winning-complex inclusion rate is monotonically non-increasing in `a ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` under all three rules.
- **H5 (Noise decay & deterministic anchor)**: Across the noise sweep `eps ∈ {0.01, 0.05, 0.15, 0.30, 0.50}` at `(a = 1.0, r = 1.0)` and `(a = 0.50, r = 0.50)`, mean clamped `Φ_4` is monotonically non-increasing in `eps`, collapses to `0.0` at `eps = 0.50`, and is strictly lower at `eps >= 0.15` than at the `eps = 0.01` anchor (whenever the anchor is positive).
- **H6 (PyPhi 4.0 upstream issue audit)**: Active empirical auditing of PyPhi 4.0 (`b78d0e342`) during this study reproduces at least 5 distinct upstream bugs, numerical discrepancies, or performance/ergonomics issues with exact `file:line` references and minimal reproducers saved in `results/pyphi_audit.json`.
