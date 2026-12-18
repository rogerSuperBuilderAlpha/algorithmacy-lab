# Pre-Registered Hypotheses: Node Self-Loop Memory & Institutional Inertia in Human–Algorithm Governance (n = 4)

**Study path:** `org_frontier/studies/self_loop_inertia_stickiness_n4/`  
**Branch:** `study/dec18-self-loop-inertia-n4`  
**Date:** 2026-12-18  
**Status:** Pre-registered before running any PyPhi computation (Commit 1).

---

## 1. Research Question

In human–algorithm governance, human and institutional actors (`H` = Human decision-maker, `R` = Regulator) often carry **institutional inertia**: precedent, procedure, and bureaucracy make their next state a mixture of their external inputs and their own previous state. Algorithmic and operational nodes (`A` = Algorithm, `O` = Outcome) can also retain state (model memory, outcome persistence), but usually on a different time scale.

We model this as **node self-loop stickiness**: each node mixes its external logic update with its own previous state. We ask:
1. Does frozen institutional stickiness (`s_H = 1.0`) expel the human/institutional nodes `{H, R}` and collapse the winning complex to the algorithmic–operational dyad `{A, O}`?
2. Does moderate self-loop memory (`s_H = 0.25–0.50`) stabilize or degrade 4-node integration `Φ_4`?
3. Does fast, stateless AI (`s_A = 0.0`) paired with sticky human/institutional nodes fracture 4-node integration?

---

## 2. Exact Causal Model

Nodes in canonical order: `(H, A, O, R) = (0, 1, 2, 3)`.

### Topology: strongly connected 4-node cycle + feedback
- Forward cycle `H → A → O → R → H`.
- Feedback (reverse cycle) `H ← A ← O ← R ← H`.
- Under `MAJ`, each node also reads the node two steps away (cross-feedback): `H ← O`, `A ← R`, `O ← H`, `R ← A`.

### Parameters
- Human/institutional stickiness: `s_H ∈ {0.0, 0.25, 0.50, 0.75, 1.0}` (applied to `H` and `R`).
- Algorithmic/operational stickiness: `s_A ∈ {0.0, 0.50, 1.0}` (applied to `A` and `O`).
- Coordination rule: `rule ∈ {AND, XOR, MAJ}`.
- Bit-flip noise: `eps = 0.05` on the 45-cell main grid (`5 × 3 × 3`), plus noise sweep `eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` on 4 corners `(s_H, s_A) ∈ {(0.0, 0.0), (1.0, 0.0), (0.50, 0.50), (1.0, 1.0)}` × 3 rules = 12 curves (60 additional unique networks; **105 unique 4-node networks** total).

### Exact Node Transition Equations
For each binary state `(H, A, O, R) ∈ {0, 1}^4`, define external logic `g_i`:
- **`AND`:** `g_H = R & A`, `g_A = H & O`, `g_O = A & R`, `g_R = O & H`.
- **`XOR`:** `g_H = R ^ A`, `g_A = H ^ O`, `g_O = A ^ R`, `g_R = O ^ H`.
- **`MAJ`** (`MAJ(x, y, z) = 1 if x + y + z ≥ 2 else 0`): `g_H = MAJ(R, A, O)`, `g_A = MAJ(H, O, R)`, `g_O = MAJ(A, R, H)`, `g_R = MAJ(O, H, A)`.

Self-loop mixing with previous state:
- `p_H^det = (1 - s_H) * g_H + s_H * H`
- `p_A^det = (1 - s_A) * g_A + s_A * A`
- `p_O^det = (1 - s_A) * g_O + s_A * O`
- `p_R^det = (1 - s_H) * g_R + s_H * R`

Bit-flip noise `eps` is applied symmetrically to every node:
```
P(X_i(t+1) = 1 | H, A, O, R) = (1 - 2 * eps) * p_i^det + eps
```

### Exact Structural Connectivity Matrix (`cm`, rows = source, columns = target)
- `H`: from `R`, `A` (and `O` under `MAJ`) if `s_H < 1.0`; self `H → H` if `s_H > 0.0`.
- `A`: from `H`, `O` (and `R` under `MAJ`) if `s_A < 1.0`; self `A → A` if `s_A > 0.0`.
- `O`: from `A`, `R` (and `H` under `MAJ`) if `s_A < 1.0`; self `O → O` if `s_A > 0.0`.
- `R`: from `O`, `H` (and `A` under `MAJ`) if `s_H < 1.0`; self `R → R` if `s_H > 0.0`.

The model is symmetric under the reversal `(H, A, O, R) → (R, O, A, H)`, which preserves the stickiness classes (`H ↔ R` share `s_H`; `A ↔ O` share `s_A`).

### IIT 4.0 Measurement Protocol
For every network and every binary state `x ∈ {0, 1}^4` (16 states), evaluate exact IIT 4.0 `pyphi.new_big_phi.sia(Subsystem(net, state, subset))` across all **11 multi-node subsets** (6 pairs, 4 triads, 1 full 4-node system).
- Raw `sia.phi` is recorded as returned by PyPhi 4.0 (negative values are logged as an upstream defect).
- Clamped integrated information: `phi_clamped = max(0.0, float(sia.phi))`.
- A **positive-Φ state** has `max_S phi_clamped(S) > 1e-12`; its winning complex(es) are all subsets within `1e-9` of that maximum. Node inclusion for node `v` is the fraction of positive-Φ states in which `v` belongs to the winning complex(es) (split evenly across tied winners).

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Frozen bureaucracy expels {H, R}):** At `(s_H = 1.0, s_A = 0.0, eps = 0.05)`, `H` and `R` are frozen self-latches with no inputs from others, so `mean clamped Φ_4 = 0.0` bits, `H` and `R` inclusion are both `0.0%`, and `{A, O}` is the unique winning complex on `100%` of positive-Φ states across `AND`, `XOR`, and `MAJ`.
- **H2 (Moderate institutional memory stabilizes Φ_4):** At `s_A = 0.0, eps = 0.05`, for every rule, the average of `mean clamped Φ_4` over `s_H ∈ {0.25, 0.50}` is greater than or equal to `mean clamped Φ_4` at `s_H = 0.0`.
- **H3 (Fast stateless AI + sticky humans fractures 4-node integration):** At `(s_H = 0.50, s_A = 0.0)` and `(s_H = 0.75, s_A = 0.0)`, `eps = 0.05`, the unique 4-node `{H, A, O, R}` win fraction is `< 50%` for `AND`, `XOR`, and `MAJ`.
- **H4 (Rule ordering and frozen-algorithm effect across the 45-cell main grid):** Averaged over all 15 `(s_H, s_A)` cells at `eps = 0.05`, `mean clamped Φ_4` strictly orders `XOR > AND > MAJ`, and mean `{A, O}` inclusion (average of `A` and `O` inclusion) at `s_A = 0.0` is strictly greater than at `s_A = 1.0` for every rule.
- **H5 (Monotonic noise decay):** Across all 12 `(corner, rule)` noise curves (`eps ∈ {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`), `mean winning clamped Φ` and `mean clamped Φ_4` are monotonically non-increasing (within `1e-9`) as `eps` increases from `0.0` to `0.50`, reaching `0.0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 upstream audit):** The study and its audit harness reproduce `≥ 7` distinct upstream PyPhi 4.0 defects (pinned `b78d0e342`) with exact `file:line` references while leaving all 77 `site-packages/pyphi/**/*.py` files unmodified.

---

## 4. Pre-Registered Controls (C1–C3)

- **C1 (TPM/CM integrity & eps = 0.50 null):**
  - All 105 network TPMs have shape `(16, 4)`, values in `[0, 1]`, and match the analytical formulas within `1e-12`; the structural `cm` matches the specification above.
  - At `eps = 0.50` across all 12 `(corner, rule)` networks, `max clamped Φ ≤ 1e-12` over all subsets and states.
- **C2 (Node-relabeling invariance audit):**
  - Reversing node order `(H, A, O, R) → (R, O, A, H)` on 4 networks (`(1.0, 0.0)` for `AND`, `XOR`, `MAJ` and `(0.50, 0.50, XOR)`) across all 11 subsets × 16 states (704 paired `sia()` comparisons). Report exact raw and clamped relabeling asymmetries. C2 passes if clamped asymmetries = 0.
- **C3 (PyPhi SHA-256 immutability):**
  - Combined SHA-256 across all 77 `site-packages/pyphi/**/*.py` files is unchanged before and after execution (expected `7bf48781b0d3824a22e93ccb03957901f06c507b8601e7a3fa5380a96e94a011`).
