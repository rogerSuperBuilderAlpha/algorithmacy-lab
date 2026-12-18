# Pre-Registered Hypotheses: `causal_bottleneck_hourglass_n4`

**Date:** 2026-12-18  
**Branch:** `study/dec18-hourglass-bottleneck-n4`  
**Engine:** Exact IIT 4.0 (`pyphi.new_big_phi.sia()`, pinned PyPhi `b78d0e342`, `PROGRESS_BARS = False`, `PARALLEL = False`, `--jobs 2`).

## 1. Causal Topology and Parameterization

We study a 4-node binary organizational network with nodes `(H1, H2, A, O)` indexed `(0, 1, 2, 3)`:
- `H1, H2`: two human inputs.
- `A`: single algorithmic choke-point (bottleneck) receiving inputs strictly from `{H1, H2}`.
- `O`: institutional outcome receiving input from `A` and, when bypassed, directly from `{H1, H2}`.
- Institutional feedback `O -> {H1, H2}` controlled by feedback strength `f in {0.0, 0.5, 1.0}`.
- Direct human bypass `{H1, H2} -> O` controlled by bypass strength `b in {0.0, 0.25, 0.5, 0.75, 1.0}`, where `b = 0.0` is a pure choke-point hourglass and `b = 1.0` adds full direct human-to-outcome channels alongside `A -> O`.

### Mechanisms

For state `x = (x_H1, x_H2, x_A, x_O) in {0, 1}^4` (LOLI little-endian state index `s = x_H1 + 2*x_H2 + 4*x_A + 8*x_O`):

1. **Human nodes `H1, H2`:**
   `p_H1_raw(x; f) = p_H2_raw(x; f) = (1 - f) * 0.5 + f * x_O`
2. **Algorithmic choke-point `A`:**
   `p_A_raw(x) = g_rule^(2)(x_H1, x_H2)`, where:
   - `AND`: `1 if (x_H1 == 1 and x_H2 == 1) else 0`
   - `XOR`: `x_H1 ^ x_H2`
   - `MAJ`: `0.5 * (x_H1 + x_H2)` (unbiased 2-input majority: 0 on (0,0), 0.5 on (1,0)/(0,1), 1 on (1,1))
3. **Institutional outcome `O`:**
   `p_O_raw(x; b) = (1 - b) * x_A + b * g_rule^(3)(x_H1, x_H2, x_A)`, where:
   - `AND`: `1 if (x_H1 + x_H2 + x_A == 3) else 0`
   - `XOR`: `x_H1 ^ x_H2 ^ x_A`
   - `MAJ`: `1 if (x_H1 + x_H2 + x_A >= 2) else 0`
4. **Symmetric channel noise `eps in [0, 0.5]`:**
   `P(X_j(t+1) = 1 | X(t) = x) = (1 - 2 * eps) * p_j_raw(x) + eps` for every node `j in {0, 1, 2, 3}`.

### Sweep Design
- **Main grid (`eps = 0.05`):** 3 rules `{AND, XOR, MAJ}` x 3 feedback levels `{0.0, 0.5, 1.0}` x 5 bypass levels `{0.0, 0.25, 0.5, 0.75, 1.0}` = 45 networks.
- **Corner noise sweep:** 2 corners `(f=1.0, b=0.0)` and `(f=1.0, b=1.0)` x 3 rules `{AND, XOR, MAJ}` x 6 noise levels `eps in {0.0, 0.01, 0.05, 0.15, 0.30, 0.50}` = 36 corner evaluations (30 new unique networks beyond the main grid; 75 unique networks total).
- For every network and every reachable state (all 16 states for `eps > 0`), we compute exact `sia()` for all 11 candidate subsets of size >= 2 (6 pairs, 4 triads, 1 full 4-node system) to record whole-system `Phi_4`, winning-complex `Phi`, whole-system win rate, choke-point `A` inclusion, and human `{H1, H2}` inclusion.

## 2. Controls
- **C1 (Max-entropy null):** At `eps = 0.50`, maximum clamped `Phi` across all states, rules, corners, and subsets equals `0.0` (tol `1e-12`).
- **C2 (Node-relabeling invariance):** Exhaustive sweep over all 24 permutations of `(0, 1, 2, 3)` on 3 representative networks (`AND`, `XOR`, `MAJ` at `f=1.0, b=0.5, eps=0.05`) across all 16 states; report both raw `sia.phi` and clamped `max(0.0, sia.phi)` maximum absolute asymmetries.
- **C3 (Analytic CM exactness & PyPhi integrity):** Analytic CM matches TPM-derived causal dependence on 100% of evaluated networks; SHA-256 verification confirms `0/77` `site-packages/pyphi/**/*.py` files were modified.

## 3. Pre-Registered Quantitative Hypotheses (H1–H6)

- **H1 (Bypass vs Pure Hourglass Integration):** At `f = 1.0, eps = 0.05`, adding full direct human-to-outcome bypass channels (`b = 1.0`) strictly increases state-averaged clamped whole-system `Phi_4` relative to the pure choke-point hourglass (`b = 0.0`) for at least 2 of the 3 rules (`AND`, `XOR`, `MAJ`), with a relative gain `>= 25%` on `XOR`.
- **H2 (Feedback Necessity):** At `f = 0.0, eps = 0.05` (feedforward hourglass), across all 15 `(rule, b)` configurations and all 16 states, both mean clamped whole-system `Phi_4` and maximum clamped subset `Phi` equal `0.0` (within `1e-12`).
- **H3 (Choke-Point Dominance & Human Inclusion Under Bypass):** At `f = 1.0, eps = 0.05` (pooled across `{AND, XOR, MAJ}`), in the pure hourglass (`b = 0.0`), choke-point `A` appears in `>= 90%` of positive-`Phi` winning complexes and exceeds mean individual human inclusion (`0.5 * (P(H1) + P(H2))`) by at least `+10` percentage points; at full bypass (`b = 1.0`), this `A`-minus-human inclusion gap narrows by at least `50%` relative to `b = 0.0`.
- **H4 (Rule Ordering):** At `f = 1.0, eps = 0.05`, averaged across all 5 bypass levels `b in {0.0, 0.25, 0.5, 0.75, 1.0}`, mean clamped whole-system `Phi_4` satisfies the strict ordering `Phi_4(XOR) > Phi_4(AND) > Phi_4(MAJ)`, with ratio `Phi_4(XOR) / Phi_4(MAJ) >= 1.5`.
- **H5 (Noise Monotonicity Across Corners):** Across all 6 corner-rule series (`{AND, XOR, MAJ}` x `{(f=1.0, b=0.0), (f=1.0, b=1.0)}`), mean clamped whole-system `Phi_4(eps)` is monotonically non-increasing across `eps in {0.01, 0.05, 0.15, 0.30, 0.50}` (within `1e-12`) with `Phi_4(0.50) = 0.0`, while the noiseless limit `eps = 0.0` triggers `StateUnreachableError` on subsets so evaluable state-subset coverage drops strictly below `100%`.
- **H6 (PyPhi 4.0 Upstream Defect Reproduction):** The study and its audit probes on pinned PyPhi `b78d0e342` reproduce at least 7 distinct upstream PyPhi 4.0 defects with exact `file:line` provenance in `results/pyphi_audit.json`.
