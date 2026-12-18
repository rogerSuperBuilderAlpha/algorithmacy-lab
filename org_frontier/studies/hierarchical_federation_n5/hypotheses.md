# Hypotheses: Hierarchical / Federated Two-Tier Platforms (`hierarchical_federation_n5`)

**Date:** 2026-12-17  
**Branch:** `study/dec17-hierarchical-federation-n5`  
**Runtime:** Exact IIT 4.0 via PyPhi (`b78d0e342`, stub `graphillion`), `n = 5` binary nodes, all 32 states and all 26 non-trivial subsets (`|S| >= 2`).

## 1. System Model

We model a 5-node two-tier hierarchical / federated organization with binary nodes ordered `(0: A1, 1: L1, 2: P, 3: L2, 4: A2)`:
- **Tier 0 (Workers / Local Agents):** `A1` (branch 1) and `A2` (branch 2)
- **Tier 1 (Local Managers / Sub-Platforms):** `L1` (branch 1) and `L2` (branch 2)
- **Tier 2 (Central Meta-Platform / HQ):** `P`

### 1.1 Four Canonical Architectures
1. **`Tree`**: `A1 <-> L1 <-> P <-> L2 <-> A2` (strict 2-tier hierarchy, 4 bidirectional edges, no lateral links).
2. **`Bridged-Managers`**: `Tree` + lateral manager link `L1 <-> L2` (5 bidirectional edges; closes the central management triad `{L1, P, L2}`).
3. **`Bridged-Workers`**: `Tree` + lateral worker link `A1 <-> A2` (5 bidirectional edges; closes the outer 5-cycle `A1-L1-P-L2-A2-A1`).
4. **`Ring-with-Hub`**: `A1 <-> L1 <-> L2 <-> A2 <-> A1` + hub `P <-> L1, L2` (6 bidirectional edges; combines both lateral links with the central hub).

### 1.2 Independent-Channel Gating TPM
Each directed edge carries an independent activation probability:
- Upward cross-tier edges (`A1 -> L1`, `A2 -> L2`, `L1 -> P`, `L2 -> P`): weight `alpha_up in [0, 1]`.
- Downward cross-tier edges (`P -> L1`, `P -> L2`, `L1 -> A1`, `L2 -> A2`): weight `alpha_down in [0, 1]`.
- Lateral peer edges (`L1 <-> L2` in `Bridged-Managers` and `Ring-with-Hub`; `A1 <-> A2` in `Bridged-Workers` and `Ring-with-Hub`): weight `beta in [0, 1]` (set to `0` where absent).

For any node `i` with incoming edge set `In(i)` and weights `w_j`, the active input subset `K subseteq In(i)` is drawn independently with probability `prod_{j in K} w_j * prod_{j notin K} (1 - w_j)`. Given `K`, the node's raw activation probability is `f_R(x_K)`:
- `|K| = 0`: `0.5` (unbiased noise; exact causal decoupling when all incoming weights are `0`).
- `|K| = 1`: `x_j` (direct copy of the single active input).
- `|K| = 2`:
  - `COPY_MAJ`: `(x_a + x_b) / 2` (symmetric stochastic majority/copy)
  - `AND`: `x_a & x_b`
  - `XOR`: `x_a ^ x_b`
  - `NOISY_OR`: `x_a | x_b`
- `|K| = 3` (for `L1, L2` when `beta > 0`):
  - `COPY_MAJ`: `1` if `x_a + x_b + x_c >= 2` else `0` (exact 3-input majority)
  - `AND`: `x_a & x_b & x_c`
  - `XOR`: `x_a ^ x_b ^ x_c`
  - `NOISY_OR`: `x_a | x_b | x_c`

Finally, symmetric execution noise `eps in [0, 0.5)` is applied to each node independently:
`P(X_i(t+1) = 1 | x(t)) = (1 - 2*eps) * p_raw(i, x) + eps`.

### 1.3 Experimental Grid (125 Configurations, 4,000 Full 5-Node States, 104,000 Exact IIT-4.0 `sia` Evaluations)
For every configuration and every state `x in {0, 1}^5` (all 32 states), we compute exact IIT-4.0 `sia` on all 26 non-trivial subsets (`|S| >= 2`) and record:
- `whole_phi = sia(whole).phi` and clamped `whole_phi_pos = max(0, whole_phi)`,
- `top_phi = max_{|S|>=2} max(0, sia(S).phi)`,
- `top_ties`: all subsets achieving `top_phi` (within `1e-9`) whenever `top_phi > 1e-9` (else `NONE`),
- Subset-family occupancy of `top_ties`: `WHOLE_5` (`{A1,L1,P,L2,A2}`), `MGMT_TRIAD` (`{L1,P,L2}`), `LOCAL_DYAD` (`{A1,L1}` or `{A2,L2}`), `BRANCH_TRIAD` (`{A1,L1,P}` or `{P,L2,A2}`), `LATERAL_DYAD` (`{L1,L2}` or `{A1,A2}`), `RING_4` (`{A1,L1,L2,A2}`), `OTHER_4`, `OTHER_3`, `OTHER_2`.

Blocks:
1. **Main Factorial (60 configs, `eps = 0.05`)**:
   - 4 architectures `x` 4 rules (`COPY_MAJ, AND, XOR, NOISY_OR`) `x` 3 cross-tier regimes: `Balanced (0.9, 0.9)`, `Top-Down (0.4, 0.9)`, `Bottom-Up (0.9, 0.4)` with `beta = 0.8` on bridged/ring (`0.0` on `Tree`) [48 configs].
   - Moderate-lateral slice: 3 lateral architectures `x` 4 rules `x` `Balanced (0.9, 0.9)` `x` `beta = 0.4` [12 configs].
2. **Symmetric Cross-Tier Coupling Ramp (24 configs, `eps = 0.05`)**:
   - 4 architectures `x` 2 rules (`COPY_MAJ, XOR`) `x` `alpha_up = alpha_down in {0.3, 0.6, 1.0}` (`beta = 0.8` on bridged/ring).
3. **Noise Sweep (24 configs, `Balanced (0.9, 0.9)`, `beta = 0.8`)**:
   - 4 architectures `x` 2 rules (`COPY_MAJ, XOR`) `x` `eps in {0.01, 0.15, 0.30}` (combined with `eps = 0.05` from Main Factorial).
4. **Deterministic Limit Audit (8 configs, `eps = 0.0`)**:
   - 4 architectures `x` 2 rules (`COPY_MAJ, XOR`) at `(alpha_up, alpha_down, beta) = (1.0, 1.0, 1.0)`.
5. **Controls (9 configs + algebraic/symmetry audits)**: C1–C5 below.

---

## 2. Falsifiable Quantitative Hypotheses

### H1 — Strict Tree Hierarchy Fractures Locally
Across the 12 `Tree` configurations in the Main Factorial (`4 rules x 3 regimes`, 384 states):
- `WHOLE_5` appears in `top_ties` in **strictly fewer than 25%** of positive-`Phi` states (`top_phi > 1e-9`), AND
- The mean ratio `whole_phi_pos / top_phi` over positive-`Phi` states is **strictly less than 0.50**.

### H2 — Manager Bridging Collapses the Main Complex onto the Central Management Triad `{L1, P, L2}`
Across the `Balanced (0.9, 0.9), beta = 0.8` Main Factorial slice (`4 rules`, 128 states per architecture):
- `Bridged-Managers` yields a **strictly higher** fraction of positive-`Phi` states with `{L1, P, L2} in top_ties` than `Tree` by at least **+15 percentage points**, AND
- `Bridged-Managers` yields a **strictly higher** `{L1, P, L2}` main-complex occupancy than `Bridged-Workers`.

### H3 — Worker Bridging Outperforms Manager Bridging for 5-Node Whole-Federation Integration
Across the Main Factorial (`4 rules x 3 regimes`, `beta = 0.8`, 384 states per architecture):
- `Bridged-Workers` achieves a **strictly higher** mean `whole_phi_pos` than both `Tree` and `Bridged-Managers`, AND
- `Bridged-Workers` achieves a **strictly higher** fraction of positive-`Phi` states with `WHOLE_5 in top_ties` than both `Tree` and `Bridged-Managers`.

### H4 — Ring-with-Hub Raises Whole-System `Phi` Over Tree Yet Loses Exclusion Dominance to Dense Sub-Complexes
Across the Main Factorial (`4 rules x 3 regimes`, `beta = 0.8`, 384 states):
- `Ring-with-Hub` achieves a **strictly higher** mean `whole_phi_pos` than `Tree`, AND
- `WHOLE_5` appears in `top_ties` in **strictly fewer than 50%** of positive-`Phi` states in `Ring-with-Hub` (outcompeted by proper sub-complexes such as `{A1, L1, L2, A2}` or `{L1, P, L2}`).

### H5 — Rule-Class Ordering: Parity (`XOR`) Dominates Monotone Gates (`AND`, `NOISY_OR`)
Pooling across all 4 architectures `x` 3 cross-tier regimes in the Main Factorial (`beta = 0.8` for bridged/ring, 12 configs = 384 states per rule):
- `XOR` achieves a **strictly higher** mean `whole_phi_pos` than both `AND` and `NOISY_OR` by at least **+0.05 bits**, AND
- `XOR` achieves a **strictly higher** fraction of states with `whole_phi > 1e-9` than both `AND` and `NOISY_OR`.

### H6 — Balanced Cross-Tier Coupling Beats Asymmetric Hierarchies, and Noise Decays Integration Monotonically
- **H6a (Coupling Symmetry):** Pooling across all 4 architectures `x` 4 rules in the Main Factorial (`beta = 0.8` for bridged/ring, 16 configs = 512 states per regime), `Balanced (0.9, 0.9)` achieves a **strictly higher** mean `whole_phi_pos` than both `Top-Down (0.4, 0.9)` and `Bottom-Up (0.9, 0.4)`.
- **H6b (Noise Decay):** Across the 8 `(architecture, rule)` series in the Noise Sweep (`eps in {0.01, 0.05, 0.15, 0.30}`), mean `whole_phi_pos` is monotonically non-increasing in `eps` (within `1e-6`) for at least **6 of 8** series, AND declines by at least **50%** from `eps = 0.01` to `eps = 0.30` in all **8 of 8** series.

---

## 3. Explicit Negative, Null, and Algebraic Controls

- **C1 (Decoupled Upward, `alpha_up = 0.0, alpha_down = 0.9, beta = 0.8, eps = 0.05, COPY_MAJ`):**
  - `Tree`: `top_phi == 0.0` across all 32 states and all 26 subsets.
  - All 4 architectures: `P` appears in **0** positive-`Phi` subsets across all 32 states; in `Bridged-Managers` only `{L1, L2}` can be positive; in `Bridged-Workers` only `{A1, A2}` can be positive.
- **C2 (Decoupled Downward, `alpha_up = 0.9, alpha_down = 0.0, beta = 0.8, eps = 0.05, COPY_MAJ`):**
  - `Tree`: `top_phi == 0.0` across all 32 states and all 26 subsets.
  - All 4 architectures: `P` appears in **0** positive-`Phi` subsets across all 32 states.
- **C3 (Pure Product Noise, `alpha_up = 0.0, alpha_down = 0.0, beta = 0.0, eps = 0.05, Tree, COPY_MAJ`):**
  - `sia.phi == 0.0` (within `1e-12`) on all 32 states and all 26 subsets.
- **C4 (Algebraic `beta = 0` Reduction):**
  - For all 4 rules at `(alpha_up, alpha_down, eps) = (0.9, 0.9, 0.05)`, setting `beta = 0.0` in `Bridged-Managers`, `Bridged-Workers`, and `Ring-with-Hub` yields TPMs identical to `Tree` (`max |Delta TPM| == 0.0`).
- **C5 (Left-Right Mirror Symmetry Audit):**
  - Under node permutation `pi = (4, 3, 2, 1, 0)` (`A1 <-> A2, L1 <-> L2, P <-> P`), every configuration's TPM is strictly invariant (`max |Delta TPM| < 1e-15`). We record any discrepancies in PyPhi's returned `sia.phi` or `maximal_complex()` across mirror states `x` vs `pi(x)` in `results/pyphi_audit.json`.
