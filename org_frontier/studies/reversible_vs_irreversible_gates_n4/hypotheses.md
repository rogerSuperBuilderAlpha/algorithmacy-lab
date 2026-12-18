# Pre-Registered Hypotheses: Reversible (Bijective Toffoli/Fredkin) vs. Dissipative Irreversible Logic in Human–Algorithm Triads (n = 4)

**Study path:** `org_frontier/studies/reversible_vs_irreversible_gates_n4/`  
**Branch:** `study/dec18-reversible-gates-n4`  
**Date:** 2026-12-18  
**Status:** Pre-registered before running any PyPhi computation (Commit 1).

---

## 1. Research Question

Ordinary logic gates are **dissipative and irreversible**: `AND`, `OR`, and `MAJ` map several input states onto the same output, so information about the past is erased at every step. Reversible computing instead uses **bijective gates** (controlled-NOT, Toffoli, Fredkin) that permute the state space, so every state has exactly one successor and exactly one predecessor.

In a human–algorithm coordination loop `(H, A, O)` extended by an auxiliary buffer `B`, does replacing dissipative logic with a genuinely bijective reversible gate map:
1. remove the deterministic `StateUnreachableError` collapses that irreversible rules produce at `eps = 0.0`,
2. increase full 4-node integration `Phi_4` and the rate at which the full 4-node system `{H, A, O, B}` uniquely wins, and
3. change whether the human `H` is included in the winning IIT 4.0 complex?

---

## 2. Exact Causal Model

Nodes in canonical order: `(H, A, O, B) = (0, 1, 2, 3)`
- **`H` (Human):** reads the algorithm `A` and the buffer `B`.
- **`A` (Algorithm):** reads the human `H`, the outcome `O`, and the buffer `B`.
- **`O` (Outcome):** jointly determined by `H` and `A`.
- **`B` (Auxiliary Buffer):** records the human `H` and exchanges state with the algorithm `A` conditional on the outcome `O`.

### Reversible map `F_rev` (bijective on `{0,1}^4`)
Applied in sequence to `(H, A, O, B)`:
1. Toffoli: `O := O XOR (H AND A)`
2. CNOT: `B := B XOR H`
3. Fredkin: if `O = 1`, swap `A` and `B`
4. Toffoli: `H := H XOR (A AND B)`

Each step is its own inverse, so the composition is a permutation of the 16 states. (Verified by exhaustive enumeration with plain NumPy before pre-registration: 16 distinct images.) At `eps = 0`, its state-by-state TPM is a permutation matrix, so every state has in-degree 1.

### Dissipative irreversible maps `G_rule`
- **`AND`:** `H' = A AND O`, `A' = H AND B`, `O' = H AND A`, `B' = O AND A`
- **`OR`:** `H' = A OR O`, `A' = H OR B`, `O' = H OR A`, `B' = O OR A`
- **`MAJ`:** `H' = MAJ(H, A, O)`, `A' = MAJ(H, A, B)`, `O' = MAJ(H, A, O)`, `B' = MAJ(A, O, B)`, where `MAJ(x, y, z) = 1` iff `x + y + z >= 2`.

### Parameters
- Reversibility weight: `rev in {0.0, 0.25, 0.50, 0.75, 1.0}`
- Coupling: `c in {0.0, 0.50, 1.0}` (weight on the gate update versus self-retention `X_i(t)`)
- Irreversible rule: `rule in {AND, OR, MAJ}`
- Bit-flip noise: `eps = 0.05` on the 45-cell main grid (`5 x 3 x 3`), plus noise sweep `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` on 4 corners `(rev, c) in {(0.0, 1.0), (1.0, 1.0), (0.5, 0.5), (0.0, 0.0)}` x 3 rules = 12 curves (60 additional cells; **105 network evaluations** total).

### Exact transition probabilities
For each state `x = (H, A, O, B)` and node `i`:
```
p_rev_i  = (1 - c) * x_i + c * F_rev_i(x)
p_irr_i  = (1 - c) * x_i + c * G_rule_i(x)
p_det_i  = rev * p_rev_i + (1 - rev) * p_irr_i
P(X_i(t+1) = 1 | x) = (1 - 2 * eps) * p_det_i + eps
```
At `rev = 1.0` the rule has no effect, so the three rule labels give identical networks there; at `c = 0.0` every cell is the noisy identity. These duplicates are disclosed, and the count of distinct TPMs is reported alongside the 105 evaluations.

### Structural connectivity matrix (`cm`)
`cm[j, i] = 1` iff `P(X_i(t+1) = 1 | x)` (after noise) changes when input bit `j` is flipped, for at least one state `x`, tested by exhaustive enumeration at construction time (the exact minimal structural `cm`).

### IIT 4.0 measurement protocol
For every network and every state `x in {0,1}^4` (16 states), evaluate exact IIT 4.0 `pyphi.new_big_phi.sia(Subsystem(net, state, subset))` across all **11 multi-node subsets** (6 pairs, 4 triads, 1 full system).
- Raw `sia.phi` is recorded as returned (negative values logged as a PyPhi defect); `phi_clamped = max(0.0, float(sia.phi))`.
- A `StateUnreachableError` is recorded and counted, and that evaluation contributes `phi = 0.0`.
- For each state with `max_S phi_clamped(S) > 1e-12` ("positive-Phi state"), the winners are all subsets within `1e-9` of the maximum. Node inclusion for node `v` is the fraction of positive-Phi states in which `v` belongs to a winner (split equally across ties).

---

## 3. Pre-Registered Hypotheses (H1–H6)

- **H1 (Reversibility removes deterministic unreachability):** At `eps = 0.0`, `(rev = 1.0, c = 1.0)` produces **0** `StateUnreachableError`s across all 11 subsets x 16 states, and its state-by-state TPM is a permutation matrix (every state in-degree 1). At `eps = 0.0`, `(rev = 0.0, c = 1.0)` produces **>= 1** `StateUnreachableError` for each of `AND`, `OR`, and `MAJ`.
- **H2 (Reversibility maximizes 4-node integration):** At `c = 1.0, eps = 0.05`, for each rule, `mean clamped Phi_4` at `rev = 1.0` is strictly greater than at `rev = 0.0`, and `mean clamped Phi_4` is non-decreasing in `rev` across `{0.0, 0.25, 0.50, 0.75, 1.0}` (tolerance `1e-9`).
- **H3 (Reversibility maximizes unique 4-node wins):** At `c = 1.0, eps = 0.05`, the fraction of positive-Phi states uniquely won by `{H, A, O, B}` at `rev = 1.0` is `>= 50%` and is strictly greater than at `rev = 0.0` for each rule.
- **H4 (Human inclusion changes with reversibility):** At `c = 1.0, eps = 0.05`, `H` inclusion at `rev = 1.0` is strictly greater than `H` inclusion at `rev = 0.0` for each of `AND`, `OR`, and `MAJ`; and across the 45-cell main grid the grand mean `mean clamped Phi_4` orders the irreversible rules (at `rev = 0.0`) — no ordering among rules is claimed at `rev = 1.0` because they coincide.
- **H5 (Monotonic noise decay):** Across all 12 `(corner, rule)` noise curves, `mean winning clamped Phi` and `mean clamped Phi_4` are monotonically non-increasing (tolerance `1e-9`) from `eps = 0.0` to `eps = 0.50`, reaching `0.0` at `eps = 0.50`. Separately, the `rev = 1.0` curves are predicted not to jump upward from `eps = 0.0` to `eps = 0.01` (no unreachability dip at `eps = 0.0`).
- **H6 (PyPhi 4.0 upstream audit):** The study and its audit harness reproduce `>= 7` distinct upstream PyPhi 4.0 defects (pinned `b78d0e342`) with exact `file:line` references, while all 77 `site-packages/pyphi/**/*.py` files remain unmodified.

H4's second clause is operationalized as: report the `rev = 0.0` grand means by rule; H4 is SUPPORTED only if both the three `H`-inclusion comparisons hold and the rule means are reported. (The verdict rests on the `H`-inclusion comparisons.)

---

## 4. Pre-Registered Controls (C1–C3)

- **C1 (Bijection, TPM/CM integrity & null):**
  - `F_rev` has 16 distinct images; at `(rev = 1.0, c = 1.0, eps = 0.0)` the joint state-by-state TPM is a permutation matrix with every column in-degree 1.
  - All evaluated TPMs have shape `(16, 4)` with entries in `[0, 1]`.
  - At `eps = 0.50`, across all 12 `(corner, rule)` networks, `max clamped Phi <= 1e-12` over all subsets and states.
- **C2 (Node-relabeling invariance):** Reverse node order `(H, A, O, B) -> (B, O, A, H)` on 4 networks: `(1.0, 1.0, AND)`, `(0.0, 1.0, AND)`, `(0.0, 1.0, OR)`, `(0.0, 1.0, MAJ)` at `eps = 0.05`, all 11 subsets x 16 states (704 paired comparisons). Report raw and clamped asymmetries separately.
- **C3 (PyPhi immutability):** Combined SHA-256 over all 77 `site-packages/pyphi/**/*.py` files is identical before and after execution.
