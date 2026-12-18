# Pre-Registered Hypotheses: `asymmetric_clock_timescale_n4`

- **Study ID:** `asymmetric_clock_timescale_n4`
- **Date:** 2026-12-18
- **System size:** `n = 4`, nodes `(H, A, R, O)` indexed `(0, 1, 2, 3)`
- **Engine:** Exact IIT 4.0 via `pyphi.new_big_phi.sia()` (pinned PyPhi commit `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs <= 2`)
- **Pre-registration rule:** Committed alone as Commit 1 on branch `study/dec18-asymmetric-timescale-n4` before any PyPhi computation is executed.

---

## 1. Causal Model & Experimental Design

We model **asynchronous institutional clock / timescale separation** on a symmetric recurrent 4-node ring `H <-> A <-> R <-> O <-> H` (node indices `0=H, 1=A, 2=R, 3=O`).

- **Clock grouping:** Human/oversight nodes `{H, O}` share update probability `u_H`; AI/router nodes `{A, R}` share update probability `u_A`.
- **Connectivity:** Every node `i` connects to its closed ring neighborhood `{(i-1) mod 4, i, (i+1) mod 4}` (one same-clock partner, itself, and one cross-clock partner). Swapping `{H, O} <-> {A, R}` via the permutation `(0, 1, 2, 3) -> (1, 0, 3, 2)` is an exact graph automorphism.
- **Update rules `f_i(x)`:**
  - `AND`: `x_{i-1} & x_{i+1}` (conjunction of the two ring neighbors)
  - `XOR`: `x_{i-1} ^ x_{i+1}` (parity of the two ring neighbors)
  - `MAJ`: `1` if `(x_{i-1} + x_i + x_{i+1}) >= 2` else `0` (majority of closed ring neighborhood)
- **Lazy-update persistence with symmetric channel noise `eps`:**
  Each node `i` updates via `f_i(x)` with probability `u_i` and retains its previous state `x_i(t)` with probability `1 - u_i`, passed through a symmetric bit-flip channel with rate `eps`:
  ```
  p_clean(i | x) = u_i * f_i(x) + (1 - u_i) * x_i
  P(x_i(t+1) = 1 | x) = eps + (1 - 2 * eps) * p_clean(i | x)
  ```
  At `eps = 0.0`, this is exact lazy-update persistence; at `u_i = 1.0`, it reduces to standard noisy gates; at `eps = 0.50`, `P = 0.5` identically for all nodes and states (C1 null control).

### Experimental Grids
1. **Main timescale grid (`eps = 0.05`):** `(u_H, u_A) in {0.1, 0.25, 0.5, 0.75, 1.0}^2` (25 clock pairs) across `{AND, XOR, MAJ}` = **75** networks.
2. **Corner noise sweep:** 4 corners `{(1.0, 1.0), (0.1, 1.0), (1.0, 0.1), (0.1, 0.1)}` across `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` and `{AND, XOR, MAJ}` = **72** corner evaluations (**60** new networks beyond `eps = 0.05`), for **135** unique networks total.
3. **Exact subset complex search:** For each network and all `2^4 = 16` states, evaluate exact `sia()` on all `11` candidate complexes of size `>= 2` (`6` pairs, `4` triples, `1` full 4-node whole) = **176** `sia()` calls per network (**23,760** main-sweep + corner `sia()` calls, plus C2 relabeling checks).
   - Winning complex for a state: subset of size `>= 2` maximizing clamped `max(0.0, sia.phi)`, breaking ties by larger cardinality then lexicographic node tuple (if all subsets have clamped `Φ == 0`, state is marked `NONE` / fragmented).

---

## 2. Pre-Registered Hypotheses (H1–H6)

- **H1 (Synchronous matched clocks maximize whole-system `Φ_4`):**
  At `eps = 0.05`, for all three rules (`AND`, `XOR`, `MAJ`), mean clamped 4-node integration `Φ_4` attains its global maximum over the `5 x 5` `(u_H, u_A)` grid at `(u_H, u_A) = (1.0, 1.0)`, exceeding the slow-matched corner `(0.1, 0.1)` by at least `50%` and exceeding both mismatched corners `(0.1, 1.0)` and `(1.0, 0.1)` by at least `25%`.

- **H2 (Fast-AI / slow-human expels `{H, O}` in favor of `{A, R}`):**
  At `eps = 0.05` in the fast-AI / slow-human corner `(u_H = 0.1, u_A = 1.0)`, across `{AND, XOR, MAJ}`:
  1. `{H, O}` inclusion rate in the winning complex (fraction of states whose winning complex contains at least one of `H` or `O`) drops below `50%` for at least 2 of 3 rules; and
  2. Across all 48 rule-state pairs at `(0.1, 1.0)`, the fast pair `{A, R}` wins strictly more than `2x` as many states as the slow pair `{H, O}`.

- **H3 (Exact clock-swap symmetry on `Φ_4` and complex shares):**
  At `eps = 0.05`, across all `10` off-diagonal pairs `(u_H < u_A)` and all 3 rules (`30` pairs total), mean clamped `Φ_4(u_H, u_A)` equals mean clamped `Φ_4(u_A, u_H)` within `1e-9`, and the winning-complex count of `{A, R}` at `(u_H, u_A)` equals the winning-complex count of `{H, O}` at `(u_A, u_H)` for all 30 pairs.

- **H4 (Rule ordering under timescale mismatch):**
  At `eps = 0.05`, across the `5 x 5` `(u_H, u_A)` grid:
  1. `XOR` has strictly higher mean clamped `Φ_4` than both `AND` and `MAJ` at all `25/25` grid points; and
  2. `MAJ` has strictly higher mean clamped `Φ_4` than `AND` at a majority (`>= 13/25`) of grid points.

- **H5 (Noise monotonicity on fast/slow corners):**
  Across the 4 corners `{(1.0, 1.0), (0.1, 1.0), (1.0, 0.1), (0.1, 0.1)}` and 3 rules (`12` trajectories), mean clamped `Φ_4` is monotonically non-increasing as `eps` increases over `{0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` (within `1e-9` tolerance) for at least `10/12` trajectories, and reaches `0.0` at `eps = 0.50` for all `12/12`.

- **H6 (PyPhi 4.0 upstream defects reproduced):**
  Running the exact sweep, `eps = 0.0` deterministic corners, and C2 relabeling checks reproduces at least `5` distinct upstream PyPhi 4.0 defects (logged with exact `file:line` references in `results/pyphi_audit.json`) while modifying `0/77` PyPhi source files (C3).

---

## 3. Controls (C1–C3)

- **C1 (`eps = 0.50` null):** At `eps = 0.50`, all 4 corners x 3 rules x 16 states x 11 subsets must yield clamped `Φ = 0.0` (tolerance `1e-12`).
- **C2 (Relabeling invariance, raw + clamped):** Under the exact automorphism `(H, A, R, O) -> (A, H, O, R)` (and additional node permutations on the synchronous corner `(1.0, 1.0)` at `eps = 0.05`), compare both raw `sia.phi` and clamped `max(0.0, sia.phi)` across all 16 states and all 3 rules; report exact pass/fail and max discrepancy.
- **C3 (PyPhi source integrity):** Verify `0/77` `.py` files in the pinned PyPhi installation are modified, and explicitly disclose the unused `graphillion.py` stub if present in the environment/PyPhi audit.
