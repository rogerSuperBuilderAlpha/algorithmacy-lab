# Pre-registered Hypotheses — Hierarchical Two-Tier Organization (n = 5)

**Study slug:** `org_frontier/studies/hierarchical_two_tier_org_n5/`  
**Branch:** `study/dec18-hierarchical-two-tier-n5`  
**Date:** 2026-12-18  
**Status:** Pre-registered BEFORE any PyPhi execution or data generation.

---

## 1. System Definition (n = 5)

We study a 5-node binary synchronous organizational system with node ordering `(E, M_H, M_A, W1, W2)` (indices `0, 1, 2, 3, 4`):
- `E` (index `0`): Top executive.
- `M_H` (index `1`): Middle-tier human manager.
- `M_A` (index `2`): Middle-tier algorithmic manager.
- `W1` (index `3`): Frontline worker 1 (paired vertically with `M_H`).
- `W2` (index `4`): Frontline worker 2 (paired vertically with `M_A`).

### Coupling Parameters

- **Vertical command/feedback coupling** `v in {0.0, 0.5, 1.0}`:
  - Upward reporting edges: `W1 -> M_H`, `W2 -> M_A`, `{M_H, M_A} -> E`.
  - Downward command edges: `E -> {M_H, M_A}`, `M_H -> W1`, `M_A -> W2`.
- **Horizontal cross-tier peer coordination** `h in {0.0, 0.5, 1.0}`:
  - Middle-tier peer coordination: `M_H <-> M_A`.
  - Frontline peer coordination: `W1 <-> W2`.

### Transition Dynamics

For state `s = (e, mh, ma, w1, w2) in {0, 1}^5`, logic gate `rule in {AND, XOR, MAJ}`, and symmetric bit-flip noise `eps in [0.0, 0.50]`:

- **2-input gate `g2(a, b, rule)`:**
  - `AND`: `1.0` iff `a + b == 2`, else `0.0`.
  - `XOR`: `float((a + b) % 2)`.
  - `MAJ`: `0.5 * (a + b)` (exact symmetric 2-input majority with unbiased `0.5` tie-break).
- **3-input gate `g3(a, b, c, rule)`:**
  - `AND`: `1.0` iff `a + b + c == 3`, else `0.0`.
  - `XOR`: `float((a + b + c) % 2)`.
  - `MAJ`: `1.0` iff `a + b + c >= 2`, else `0.0` (exact 2-of-3 majority).
- **Noise-free activation probabilities `q_i(s)` (bilinear interpolation over `(v, h)`):**
  - `q_E(s)  = (1 - v) * 0.5 + v * g2(mh, ma)`
  - `q_MH(s) = (1 - v) * (1 - h) * 0.5 + v * (1 - h) * g2(e, w1) + (1 - v) * h * ma + v * h * g3(e, w1, ma)`
  - `q_MA(s) = (1 - v) * (1 - h) * 0.5 + v * (1 - h) * g2(e, w2) + (1 - v) * h * mh + v * h * g3(e, w2, mh)`
  - `q_W1(s) = (1 - v) * (1 - h) * 0.5 + v * (1 - h) * mh + (1 - v) * h * w2 + v * h * g2(mh, w2)`
  - `q_W2(s) = (1 - v) * (1 - h) * 0.5 + v * (1 - h) * ma + (1 - v) * h * w1 + v * h * g2(ma, w1)`
- **Noisy state-by-node TPM:** `P(X_i' = 1 | s) = (1 - 2 * eps) * q_i(s) + eps`.
- **Exact analytic connectivity matrix `CM[src, dst]`:**
  - Vertical edges (8 directed edges, present iff `v > 0`): `E <-> M_H`, `E <-> M_A`, `M_H <-> W1`, `M_A <-> W2`.
  - Horizontal edges (4 directed edges, present iff `h > 0`): `M_H <-> M_A`, `W1 <-> W2`.
  - No self-loops (`CM[i, i] = 0`).

---

## 2. Experimental Grid & Controls

- **Main grid (27 networks):** `v in {0.0, 0.5, 1.0}` x `h in {0.0, 0.5, 1.0}` x `rule in {AND, XOR, MAJ}` at `eps = 0.05`.
- **Corner noise sweep (45 additional unique networks; 54 total corner evaluations):** non-trivial corners `(v=1, h=0)`, `(v=0, h=1)`, `(v=1, h=1)` x `rule in {AND, XOR, MAJ}` x `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}`.
- **Exact IIT 4.0 evaluation:** For every network and all `2^5 = 32` states, evaluate exact `pyphi.new_big_phi.sia()` across all `26` multi-node candidate subsets (`|S| >= 2`) to obtain full-system `Phi_5` (raw and clamped `max(0.0, phi)`), winning complex (`argmax_{|S|>=2} clamped_Phi(S)`, breaking ties by larger `|S|` then lexicographic node tuple), winning `Phi`, executive `E` inclusion rate, and full 5-node win rate.
- **Controls:**
  - **C1 (Null control):** At `eps = 0.50`, `Phi = 0.000000` bits across all states and subsets.
  - **C2 (Node-relabeling invariance):** Permuting node labels via `perm = (4, 2, 0, 3, 1)` across representative connected networks and logging both raw and clamped discrepancies.
  - **C3 (Engine integrity):** Pinned PyPhi `b78d0e342` with `0/77` source files modified.

---

## 3. Pre-registered Hypotheses (H1–H6)

- **H1 (Vertical vs. Horizontal vs. Integrated Matrix `Phi_5`):** At `eps = 0.05`, pure horizontal `(v = 0, h = 1)` has exact `Phi_5 = 0.000000` bits for all three rules; both pure vertical `(v = 1, h = 0)` and integrated matrix `(v = 1, h = 1)` achieve mean `Phi_5 > 0.05` bits across rules; and adding horizontal coordination increases mean full-system integration (`mean Phi_5(v=1, h=1) > mean Phi_5(v=1, h=0)`).
- **H2 (Executive `E` Inclusion vs. Expulsion):** At `eps = 0.05`, executive `E` inclusion in the winning complex is `0.0%` at `(v = 0, h = 1)`, rises to `>= 75.0%` at `(v = 1, h = 0)`, and drops by at least `10.0` percentage points in at least one rule when moving from `(v = 1, h = 0)` to `(v = 1, h = 1)` as horizontal peer shortcuts allow sub-executive complexes to out-integrate `E`.
- **H3 (Full 5-Node Complex Win Rate):** At `eps = 0.05`, across all 27 main networks (864 network-state evaluations), the full 5-node organization wins `< 50.0%` of states overall, wins `0.0%` of states whenever `v = 0`, and reaches its highest win rate in the integrated matrix `(v = 1, h = 1)` under `XOR` (`>= 50.0%` of states).
- **H4 (Logic Rule Ordering):** Across the 18 connected (`v > 0`) main networks at `eps = 0.05`, mean full-system `Phi_5` obeys the strict ordering `XOR > MAJ > AND`, with `XOR / AND >= 2.0`.
- **H5 (Noise Monotonicity on Connected Corners):** On `(v = 1, h = 0)` and `(v = 1, h = 1)` across `{AND, XOR, MAJ}`, mean clamped `Phi_5` decreases monotonically over `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` (reaching `0.000000` at `eps = 0.50`), while `eps = 0.0` may exhibit non-monotonic drops due to deterministic `StateUnreachableError` exclusions.
- **H6 (PyPhi 4.0 Upstream Defects):** Running exact `pyphi.new_big_phi.sia()` on unmodified pinned PyPhi `b78d0e342` (`0/77` files modified) reproduces at least `8/10` tracked PyPhi 4.0 upstream defects with exact `file:line` references in `results/pyphi_audit.json`.
