# Pre-Registered Hypotheses: Automated Customs & Trade-Compliance Risk-Scoring Triad (n = 4)

- **Study slug**: `algorithmic_customs_border_screening_n4`
- **Branch**: `study/dec18-customs-screening-n4`
- **Pre-registration date**: 2026-12-18 (committed prior to running any PyPhi 4.0 experiments)
- **Engine**: Exact IIT 4.0 via PyPhi pinned at `b78d0e342` (`/workspace/obgs-venv/bin/python`, unused `graphillion` stub disclosed)

## 1. Domain & Formal Model

We model an automated customs and trade-compliance border-screening system as a 4-node binary noisy Boolean network with nodes:

- `0: X` — **Importer / Customs Broker** (files electronic cargo declarations and responds to border hold/release and audit notices)
- `1: O` — **Human Customs Officer** (reviews shipments and exercises discretionary physical inspection)
- `2: R` — **Automated Risk-Scoring Engine** (scores cargo filings and issues automated holds/releases)
- `3: A` — **Post-Clearance Audit Authority** (reconciles clearance records and calibrates compliance rules)

### Parameters
- **Risk-engine auto-hold delegation** `d in {0.0, 0.25, 0.50, 0.75, 1.0}`
- **Officer discretionary inspection feedback** `i in {0.0, 0.25, 0.50, 0.75, 1.0}`
- **Logic rules** `rule in {AND, XOR, MAJ}`:
  - `AND`: logical conjunction of inputs (`1` iff all inputs are `1`)
  - `XOR`: parity of inputs (`sum(inputs) mod 2`)
  - `MAJ`: symmetric majority (`1` if `sum > k/2`, `0` if `sum < k/2`, `0.5` on exact 2-input ties)
- **Channel noise** `eps`: `p_noisy = (1 - 2 * eps) * p_raw + eps`, with main grid at `eps = 0.05`.

### Node Update Equations (Pre-Noise `p_raw`)
- `P(X_{t+1} = 1 | s_t) = (1 - d) * f_rule(O, A) + d * f_rule(R, A)`
- `P(O_{t+1} = 1 | s_t) = (1 - d) * f_rule(X, A) + d * ((1 - i) * R + i * f_rule(X, R))`
- `P(R_{t+1} = 1 | s_t) = (1 - i) * f_rule(X, A) + i * f_rule(O, X, A)`
- `P(A_{t+1} = 1 | s_t) = (1 - i) * f_rule(X, R) + i * f_rule(O, R)`

Explicit binary connectivity matrices `cm` are derived analytically from non-zero causal dependence (edge `u -> v` exists iff varying `u` changes `P(v_{t+1}=1)` for at least one state).

## 2. Experimental Design

1. **Main Grid**: `5 x 5 x 3 = 75` systems (`d x i x rule`) at `eps = 0.05`, evaluated across all `16` states and all `11` non-singleton subsets (`|S| >= 2`) via exact IIT 4.0 `pyphi.new_big_phi.sia`.
2. **Noise Sweep**: `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at `(d = 0.50, i = 0.50)` across all 3 rules (`15` cells; `12` new beyond the main grid).
3. **Deterministic Anchors**: `eps = 0.0` at corners `(d, i) in {(0, 0), (1, 0), (0, 1), (1, 1)}` across all 3 rules (`12` cells).
4. **Controls**:
   - **C1 (`X` decoupled)**: `X` has no incoming or outgoing edges (`P(X_{t+1}=1)=0.5`, other nodes independent of `X`). Pass iff `X` inclusion is `0.0%` and clamped `Phi_4 == 0.0` on all 16 states across all 3 rules.
   - **C2 (Node relabeling invariance)**: Cyclic permutation `(X, O, R, A) -> (O, R, A, X)` on positive states at `(d=0.50, i=0.50, eps=0.05)` across all 3 rules. Pass iff max `|Phi_max - Phi_max_perm| < 1e-6` and max `|Phi_4_clamped - Phi_4_clamped_perm| < 1e-6` on all positive states (any tie-breaking differences in `maximal_complex()` are logged separately in `results/pyphi_audit.json`).
   - **C3 (`eps = 0.50` collapse)**: At `eps = 0.50`, max `|Phi|` across all 16 states, all 11 subsets, and all 3 rules is `< 1e-12`.

## 3. Pre-Registered Falsifiable Hypotheses

- **H1 (Auto-hold delegation expels the human officer)**: At `(d = 1.0, i = 0.0, eps = 0.05)`, human officer `O` has `0.0%` winning-complex inclusion across all 3 rules (`AND`, `XOR`, `MAJ`), AND the automated compliance triad `{X, R, A}` is the unique winning complex on at least `50%` of positive states in every rule.
- **H2 (Officer feedback restores `O` without unifying the 4-node system)**: At `(d = 1.0, i = 1.0, eps = 0.05)`, turning on full officer discretionary inspection feedback lifts `O` inclusion to `>= 50%` of positive states in every rule, while unique 4-node `{X, O, R, A}` wins remain `< 50%` of positive states pooled across all 3 rules.
- **H3 (Rule ordering of whole-system integration)**: Across the 75-cell main sweep (`eps = 0.05`), mean clamped whole-system `Phi_4` strictly orders `XOR > AND > MAJ`.
- **H4 (Monotonic noise decay)**: Across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` at `(d = 0.50, i = 0.50)`, mean clamped `Phi_4` is non-increasing with `eps` (and strictly decreasing from `0.01` to `0.50`) for every rule, collapsing to `0.0` at `eps = 0.50`.
- **H5 (Audit authority retention over broker under high delegation)**: Across the high-delegation regime (`d in {0.75, 1.0}`, all `i`, `eps = 0.05`), mean winning-complex inclusion of post-clearance audit `A` exceeds that of importer/broker `X` in at least 2 of the 3 rules.
- **H6 (PyPhi 4.0 upstream issue audit)**: Executing and auditing exact IIT 4.0 on this customs-screening study reproduces and logs at least 5 distinct upstream PyPhi 4.0 bugs, numerical anomalies, or performance/ergonomics defects with exact `file:line` locations and minimal reproducers in `results/pyphi_audit.json`.
