# Pre-Registered Hypotheses: Delayed Feedback & 1-Step Audit Memory Buffer (n = 4)

**Study path:** `org_frontier/studies/delayed_feedback_audit_memory_n4/`  
**Branch:** `study/dec18-delayed-feedback-memory-n4`  
**Date:** 2026-12-18  
**Status:** Pre-registered before running any PyPhi computation (Commit 1).

---

## 1. Research Question

When a human decision-maker (`H`) and an algorithmic system (`A`) coordinate to produce an immediate outcome (`O`), organizations frequently replace or supplement immediate outcome feedback with a **1-step lagged audit log / memory buffer** (`L`)—for example, periodic compliance logs, post-hoc audit trails, or delayed performance dashboards.

Does routing coordination feedback through a 1-step audit memory buffer `L`:
1. **Expand** the winning IIT 4.0 complex from the 3-node immediate triad `{H, A, O}` into an irreducible 4-node complex `{H, A, O, L}`, or
2. **Fracture** the system into a tightly coupled 2-node decision dyad `{H, A}` separated from the outcome–log chain `{O, L}`?

---

## 2. Exact Causal Model

Nodes in canonical order: `(H, A, O, L) = (0, 1, 2, 3)`
- **`H` (Human Decision-Maker):** coordinates with `A` and receives outcome feedback blended between immediate `O(t)` (weight `1 - f`) and lagged audit log `L(t)` (weight `f`).
- **`A` (Algorithm):** coordinates with `H` and receives outcome feedback blended between immediate `O(t)` (weight `1 - f`) and lagged audit log `L(t)` (weight `f`).
- **`O` (Immediate Outcome):** jointly determined by `H(t)` and `A(t)` (with `O(t)` as third input under `MAJ`).
- **`L` (1-Step Audit Log / Memory Buffer):** a true 1-step delay line copying `O(t)` with self-retention / inertia `s in {0.0, 0.50, 1.0}`.

### Parameters
- Lagged audit feedback weight: `f in {0.0, 0.25, 0.50, 0.75, 1.0}`
- Audit buffer self-retention / inertia: `s in {0.0, 0.50, 1.0}`
- Coordination rule: `rule in {AND, XOR, MAJ}`
- Bit-flip noise: `eps = 0.05` on the 45-cell main grid (`5 x 3 x 3`), plus noise sweep `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` on 4 key corners (`(0.0, 0.0)`, `(1.0, 0.0)`, `(0.5, 0.5)`, `(1.0, 1.0)`) x 3 rules = 12 curves (60 additional unique networks; **105 unique 4-node networks** total).

### Exact Node Transition Equations
For each binary state `(H, A, O, L) in {0, 1}^4`, define deterministic base probabilities `p_i^det`:

- **Under `AND`:**
  - `p_H^det = (1 - f) * (A & O) + f * (A & L)`
  - `p_A^det = (1 - f) * (H & O) + f * (H & L)`
  - `p_O^det = H & A`
- **Under `XOR`:**
  - `p_H^det = (1 - f) * (A ^ O) + f * (A ^ L)`
  - `p_A^det = (1 - f) * (H ^ O) + f * (H ^ L)`
  - `p_O^det = H ^ A`
- **Under `MAJ`** (where `MAJ(x, y, z) = 1 if x + y + z >= 2 else 0`):
  - `p_H^det = (1 - f) * MAJ(H, A, O) + f * MAJ(H, A, L)`
  - `p_A^det = (1 - f) * MAJ(H, A, O) + f * MAJ(H, A, L)`
  - `p_O^det = MAJ(H, A, O)`
- **Audit buffer `L` (all rules):**
  - `p_L^det = (1 - s) * O + s * L`

Bit-flip noise `eps` is applied symmetrically to every node `i in {H, A, O, L}`:
```
P(X_i(t+1) = 1 | H, A, O, L) = (1 - 2 * eps) * p_i^det + eps
```

### Exact Structural Connectivity Matrix (`cm`)
- `H` receives from: `A` (always), `O` (if `f < 1.0`), `L` (if `f > 0.0`), `H` (if `rule == "MAJ"`).
- `A` receives from: `H` (always), `O` (if `f < 1.0`), `L` (if `f > 0.0`), `A` (if `rule == "MAJ"`).
- `O` receives from: `H` (always), `A` (always), `O` (if `rule == "MAJ"`).
- `L` receives from: `O` (if `s < 1.0`), `L` (if `s > 0.0`).

### IIT 4.0 Measurement Protocol
For every network and every binary state `x in {0, 1}^4` (16 states), we evaluate exact IIT 4.0 `pyphi.new_big_phi.sia(Subsystem(net, state, subset))` across all **11 multi-node subsets** (6 pairs, 4 triads, 1 full 4-node system).
- Raw `sia.phi` is recorded as returned by PyPhi 4.0 (including negative values, which are logged as an upstream PyPhi defect).
- Clamped integrated information is `phi_clamped = max(0.0, float(sia.phi))`.
- For each state with `max_S phi_clamped(S) > 1e-12` ("positive-`Phi` state"), the winning complex(es) are all subsets within `1e-9` of the maximum `phi_clamped`. A **unique winner** means a single subset achieves that maximum. Node inclusion for node `v` is the fraction of positive-`Phi` states in which `v` belongs to the winning complex(es) (averaged across tied winners when ties occur).

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Passive audit log expulsion at `f = 0.0`):** At `(f = 0.0, s = 0.0, eps = 0.05)`, `L` is a pure causal sink with no outgoing edges, so `mean clamped Phi_4 = 0.0` bits, `L` inclusion is `0.0%` across `AND`, `XOR`, and `MAJ`, and `{H, A, O}` is the unique winning complex on `100%` of positive-`Phi` states across all three rules.
- **H2 (Pure 1-step lagged feedback expands to 4 nodes under `XOR` but fractures under `AND`/`MAJ`):** At `(f = 1.0, s = 0.0, eps = 0.05)`, `XOR` achieves `>= 80%` unique 4-node `{H, A, O, L}` wins on positive-`Phi` states with strictly higher `mean clamped Phi_4` than both `AND` and `MAJ`, while `AND` and `MAJ` each achieve `< 50%` unique 4-node `{H, A, O, L}` wins.
- **H3 (Frozen audit archive collapses the complex to `{H, A}`):** At `(f = 1.0, s = 1.0, eps = 0.05)`, `O` is a pure sink and `L` is an exogenous self-latch, so `mean clamped Phi_4 = 0.0` bits, `O` and `L` inclusion are both `0.0%`, and the 2-node dyad `{H, A}` is the unique winning complex on `100%` of positive-`Phi` states across `AND`, `XOR`, and `MAJ`.
- **H4 (Rule ordering and inertia effect across the 45-cell main grid):** Averaged over all 15 `(f, s)` cells at `eps = 0.05`, `mean clamped Phi_4` strictly orders `XOR > AND > MAJ`, and mean `L`-inclusion at `s = 0.0` is strictly greater than at `s = 1.0` for every rule.
- **H5 (Monotonic noise decay):** Across all 12 `(corner, rule)` noise curves (`eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), `mean winning clamped Phi` and `mean clamped Phi_4` are monotonically non-increasing (within `1e-9` tolerance) as `eps` increases from `0.0` to `0.50`, reaching `0.0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 upstream software-engineering audit):** Running the study and its dedicated PyPhi 4.0 audit harness reproduces `>= 7` distinct upstream PyPhi 4.0 defects (pinned `b78d0e342`) with exact `file:line` references while leaving all 77 `site-packages/pyphi/**/*.py` files unmodified on disk.

---

## 4. Pre-Registered Controls (C1–C3)

- **C1 (Null & sink bounds):**
  - At `eps = 0.50` across all 12 `(corner, rule)` networks (2,112 `sia()` calls), `max clamped Phi <= 1e-12`.
  - At `f = 0.0` across all `s in {0.0, 0.50, 1.0}` and all 3 rules at `eps = 0.05`, `mean clamped Phi_4 <= 1e-12`.
- **C2 (Node-relabeling invariance audit):**
  - Reversing node order `(H, A, O, L) -> (L, O, A, H)` on 4 networks (`(1.0, 0.0)` for `AND`, `XOR`, `MAJ` and `(0.5, 0.5, XOR)`) across all 11 subsets x 16 states (704 paired `sia()` comparisons). Report exact raw and clamped relabeling asymmetries.
- **C3 (TPM integrity & PyPhi immutability):**
  - All 105 network TPMs have shape `(16, 4)`, probabilities in `[0.0, 1.0]`, and match analytical formulas within `1e-12`.
  - Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files is unchanged before and after execution (`7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).
