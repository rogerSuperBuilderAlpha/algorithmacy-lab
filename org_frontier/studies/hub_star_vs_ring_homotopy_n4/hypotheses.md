# Pre-Registered Hypotheses: Hub Star vs. Ring Homotopy (n = 4)

**Study:** `hub_star_vs_ring_homotopy_n4`  
**Date:** 2026-12-18  
**Status:** Pre-registered BEFORE any PyPhi execution (Commit 1)  
**Engine:** Exact IIT 4.0 via pinned PyPhi `b78d0e342` (`pyphi.new_big_phi.sia()`, `PROGRESS_BARS = False`, `PARALLEL = False`, `0/77` PyPhi files modified)

---

## 1. Causal System & Experimental Design

We study a 4-node organizational coordination system with nodes `(H1, H2, A, O)` (two humans `H1, H2`, one algorithmic hub `A`, one organizational outcome/ops node `O`) along a continuous causal homotopy `alpha in {0.0, 0.25, 0.5, 0.75, 1.0}`:

- **Centralized Star Hub (`alpha = 0.0`):** `A` is bidirectionally coupled to `H1, H2, O` (`A <-> H1`, `A <-> H2`, `A <-> O`), with zero peer edges among `{H1, H2, O}` (6 directed edges; `deg(A) = 3`, `deg(H1) = deg(H2) = deg(O) = 1`).
- **Decentralized Bidirectional Ring (`alpha = 1.0`):** `H1 <-> A <-> O <-> H2 <-> H1` (8 directed edges; degree 2 in and out for every node, full topological symmetry).
- **Convex State-by-Node Homotopy (`alpha in [0, 1]`):**
  For each node `i`, topology `G in {star, ring}`, rule `r in {AND, XOR, MAJ}`, coupling `c in [0, 1]`, and symmetric bit-flip noise `eps in [0, 0.5]`:
  - Deterministic/unbiased rule output on parent set `Pa_G(i)` of size `d = |Pa_G(i)|` with `k = sum(s_{Pa_G(i)})`:
    - `AND`: `1.0` if `k == d` else `0.0`
    - `XOR`: `1.0` if `k % 2 == 1` else `0.0`
    - `MAJ`: `1.0` if `2*k > d`, `0.0` if `2*k < d`, `0.5` if `2*k == d` (unbiased tie on even degree)
  - Per-topology conditional probability:
    `P_G(X_i' = 1 | s) = 0.5 + (1 - 2*eps) * c * (f_r(s_{Pa_G(i)}) - 0.5)`
  - Homotopy conditional probability (conditionally independent across nodes given `s`):
    `P_alpha(X_i' = 1 | s) = (1 - alpha) * P_star(X_i' = 1 | s) + alpha * P_ring(X_i' = 1 | s)`

### Sweeps
1. **Main homotopy x coupling x rule grid (`eps = 0.05`):**
   `alpha in {0.0, 0.25, 0.5, 0.75, 1.0}` x `c in {0.0, 0.25, 0.5, 0.75, 1.0}` x `rule in {AND, XOR, MAJ}` = **75 evaluations**.
2. **Corner noise sweep (`c = 1.0`):**
   `alpha in {0.0, 1.0}` x `rule in {AND, XOR, MAJ}` x `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` = **36 evaluations** (30 unique beyond the 6 overlapping `c = 1.0, eps = 0.05` cells -> **105 unique evaluations** total).
3. **Per-evaluation exact IIT 4.0 measurement:**
   All 16 full-network states `s in {0, 1}^4` x all 11 multi-node candidate subsystems (6 pairs + 4 triads + 1 full 4-node system) = **176 exact `sia()` calls per evaluation** (**18,480** main-grid + corner `sia()` calls, plus C2 relabeling invariance calls).
   Clamped whole-system integration is `Phi_4 = max(0.0, sia.phi)`; raw `sia.phi` is also recorded to audit negative-phi and short-circuit behavior.

### Controls
- **C1 (Null noise control):** At `eps = 0.50` (all 6 corner cases) and `c = 0.0` (all 15 main-grid cases), every subsystem in every state has `max(0, sia.phi) == 0.0` (max deviation `<= 1e-12`).
- **C2 (Node-relabeling invariance):** Permuting node order `(H1, H2, A, O) -> (O, A, H2, H1)` on representative star (`alpha = 0.0`), hybrid (`alpha = 0.5`), and ring (`alpha = 1.0`) cells across `{AND, XOR, MAJ}` at `c = 1.0, eps = 0.05` (9 cells x 16 states x 11 subsets = 1,584 paired `sia()` calls). We log both **raw** `sia.phi` differences and **clamped** `max(0.0, sia.phi)` differences (tolerance `1e-9`).
- **C3 (Pinned PyPhi integrity):** Verify SHA-256 hashes of all 77 `.py` files in `pyphi` against `pyphi-1.2.1.dev1470+gb78d0e342.dist-info/RECORD` (`0/77` modified). Disclose the unused `graphillion.py` stub in `FINDINGS.md`.

---

## 2. Pre-Registered Quantitative Hypotheses (H1–H6)

- **H1 (Star vs. Ring vs. Hybrid whole-system `Phi_4`):**
  At `c = 1.0, eps = 0.05` pooled across `{AND, XOR, MAJ}` (48 state-rule instances per `alpha`), mean clamped whole-system `Phi_4` obeys the strict ordering `Phi_4(alpha = 1.0) > Phi_4(alpha = 0.5) > Phi_4(alpha = 0.0)`, with `Phi_4(alpha = 1.0) - Phi_4(alpha = 0.0) >= 0.05` bits.
- **H2 (Hub `A` dominance vs. Human `{H1, H2}` inclusion across `alpha`):**
  At `c = 1.0, eps = 0.05` pooled across `{AND, XOR, MAJ}`, the hub-vs-human inclusion skew `S(alpha) = P(A in winner) - 0.5 * (P(H1 in winner) + P(H2 in winner))` is strictly greater on the centralized star than on the decentralized ring by at least `0.10` (`S(0.0) - S(1.0) >= 0.10`), AND mean human inclusion `0.5 * (P(H1 in winner) + P(H2 in winner))` is strictly higher on the ring than on the star.
- **H3 (Full 4-node complex win rate under Star vs. Ring):**
  At `c = 1.0, eps = 0.05` pooled across `{AND, XOR, MAJ}`, the fraction of states whose winning complex (maximum clamped `Phi > 0`, breaking ties in favor of larger cardinality) is the full 4-node system `{H1, H2, A, O}` is strictly higher on the decentralized ring (`alpha = 1.0`) than on the centralized star (`alpha = 0.0`) by at least `0.15` (15 percentage points).
- **H4 (Rule ordering `XOR > AND > MAJ`):**
  Pooled across all five homotopy values `alpha in {0.0, 0.25, 0.5, 0.75, 1.0}` at `c = 1.0, eps = 0.05`, mean clamped whole-system `Phi_4` satisfies `Phi_4(XOR) > Phi_4(AND) > Phi_4(MAJ)`, with `Phi_4(XOR) - Phi_4(AND) >= 0.10` bits and `Phi_4(AND) - Phi_4(MAJ) >= 0.02` bits.
- **H5 (Noise monotonicity on Star and Ring corners):**
  Along `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` at `c = 1.0`, mean clamped whole-system `Phi_4` is monotonically non-increasing (`Phi_4(eps_k) >= Phi_4(eps_{k+1}) - 1e-9`) for all 6 `(alpha in {0.0, 1.0}) x (rule in {AND, XOR, MAJ})` corner series, reaching `0.0` at `eps = 0.50`.
- **H6 (PyPhi 4.0 upstream defects):**
  At least 5 distinct upstream PyPhi 4.0 (`b78d0e342`) defects reproduce live during this study with exact `file:line` references and `0/77` PyPhi files modified, including negative raw `sia.phi`, short-circuit early-stop raw relabeling asymmetry, dead-code `if partitions == "GENERAL":` guard, subset `StateUnreachableError` at `eps = 0.0`, `StateUnreachableError` pickle message doubling, and `to_json()` `_ties` `KeyError`.
