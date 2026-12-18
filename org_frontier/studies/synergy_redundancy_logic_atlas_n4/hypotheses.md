# Hypotheses: Complete 4-Node Logic-Gate Synergy vs. Redundancy Atlas (`synergy_redundancy_logic_atlas_n4`)

*Pre-registered before running any PyPhi experiments. Pin: PyPhi 4.0 (`b78d0e342`), `PRECISION = 13`, `SYSTEM_PARTITION_TYPE = SET_UNI/BI`, stub `graphillion` (not invoked by whole-system `sia`).*

## Experimental Design

We build a controlled, balanced 120-network exact IIT-4.0 atlas over `n = 4` binary nodes `(A, B, C, D)` with no self-loops:

- **4 canonical 4-node topologies** (directed adjacency matrix `cm[u, v] = 1` iff `u -> v`):
  1. `Star_Hub`: Hub `A` (node 0) receives from leaves `B, C, D` (`k_0 = 3`); each leaf receives from `A` (`k_1 = k_2 = k_3 = 1`).
  2. `Directed_Ring`: Pure 4-cycle `A -> B -> C -> D -> A` (`k_i = 1` for all `i`).
  3. `Bidirectional_Ring`: Undirected 4-cycle `A <-> B <-> C <-> D <-> A` (`k_i = 2` for all `i`).
  4. `Dense_Clique`: All-to-all without self-loops (`k_i = 3` for all `i`).
- **10 Boolean gate configurations** (7 pure + 3 mixed hub/node-0 vs. peer/nodes-1,2,3):
  - **Monotone (pure):** `AND`, `OR`, `MAJ` (strict majority `sum(x) > k/2`).
  - **Affine / GF(2)-linear (pure):** `XOR` (`sum(x) mod 2`), `XNOR` (`1 - (sum(x) mod 2)`).
  - **Non-monotone, non-affine (pure):** `NAND`, `NOR`.
  - **Mixed (node 0 vs. nodes 1, 2, 3):** `MIX_H_AND_L_XOR`, `MIX_H_XOR_L_AND`, `MIX_H_MAJ_L_XOR`.
  - *(Structural note: for `k = 1` nodes—all nodes of `Directed_Ring` and leaves of `Star_Hub`—`AND`, `OR`, `MAJ`, and `XOR` reduce to `COPY`, while `XNOR`, `NAND`, and `NOR` reduce to `NOT`. For `k = 2` (`Bidirectional_Ring`), strict `MAJ` reduces to `AND`. All local Boolean metrics—average sensitivity `I[f]`, Walsh-Hadamard degree `deg(f)`, higher-order Fourier weight `W_{>=2}(f)`, and monotonicity flag—are computed per node at its actual in-degree `k_i`.)*
- **3 symmetric channel noise levels:** `eps in {0.0, 0.05, 0.15}`, where `P(X_i' = 1 | x) = (1 - eps) * f_i(x) + eps * (1 - f_i(x))`.
- **Exact IIT-4.0 evaluation:** For every network (120 atlas + controls) and all 16 states `s in {0,1}^4`, evaluate `pyphi.new_big_phi.sia` on all 11 non-trivial subsets (`|S| >= 2`: 6 pairs, 4 triples, 1 full 4-node system), plus a full PyPhi upstream audit comparing `sia`, `maximal_complex()`, `system_state` ties, negative `sia.phi` rates, and `0 <-> 1` De Morgan duality breaks.

## Pre-registered Falsifiable Hypotheses

- **H1 (Non-monotonicity drives unique 4-node full-core survival):** Across the 3 multi-input topologies (`Star_Hub`, `Bidirectional_Ring`, `Dense_Clique`) and all 3 noise levels, pure non-monotone gates (`XOR, XNOR, NAND, NOR`) achieve a strictly higher mean unique 4-node core survival rate (`unique_full_core`: fraction of reachable states with `top_phi > 0` and `top_subsets == [(0,1,2,3)]`) than pure monotone gates (`AND, OR, MAJ`) by at least **+0.15** (15 percentage points), and this advantage holds within at least **2 of 3** multi-input topologies.
- **H2 (Three-way class separation & sensitivity scaling):** Across the 3 multi-input topologies and all 3 noise levels, mean clamped whole-system integration `mean(max(0, Phi_4))` follows the strict ordering `affine (XOR, XNOR) > nonmon_nonaffine (NAND, NOR) >= monotone (AND, OR, MAJ)` with `affine >= 2.0 * monotone`, and mean node average sensitivity `I[f]` correlates positively with `mean(max(0, Phi_4))` across all 120 atlas networks with Spearman `rho >= +0.50`.
- **H3 (Noise narrows the affine-to-monotone ratio):** Increasing noise from `eps = 0.0` to `eps = 0.15` across the 3 multi-input topologies reduces the relative ratio `mean_pos_phi(affine) / mean_pos_phi(monotone)` by at least **20%**, while `affine` remains strictly greater than `monotone` at `eps = 0.15`.
- **H4 (Mixed hub-vs-leaf asymmetry):** Across the 3 multi-input topologies (pooled over noise levels), placing parity at node 0 (`MIX_H_XOR_L_AND`) yields both higher `mean(max(0, Phi_4))` and higher `unique_full_core` rate than placing conjunction at node 0 (`MIX_H_AND_L_XOR`) on at least **2 of 3** multi-input topologies.
- **H5 (Gate-class stratification of PyPhi negative-`Phi` and tie pathologies):** Across all 120 atlas networks, monotone and non-affine gates (`AND, OR, MAJ, NAND, NOR`) have a strictly higher negative `sia.phi` incidence (`sia.phi < -1e-9`) than affine parity gates (`XOR, XNOR`) by at least **+5 percentage points**; conversely, affine parity gates exhibit a strictly higher `maximal_complex()` tie rate (among positive-`Phi` states) on at least **2 of 4** topologies.
- **H6 (De Morgan `0 <-> 1` duality holds on `Phi > 0` and breaks on negative `sia.phi`):** Across all `4,224` exact De Morgan dual subset-state pairs (`AND(s)` vs `OR(1-s)` and `NAND(s)` vs `NOR(1-s)` over 4 topologies x 3 noise levels x 16 states x 11 subsets), **100%** of positive-`Phi` pairs (`min(Phi_a, Phi_b) > 1e-9`) satisfy `|Phi_a - Phi_b| <= 1e-9`, whereas at least **10%** of negative-`Phi` pairs (`min(Phi_a, Phi_b) < -1e-9`) break De Morgan duality (`|Phi_a - Phi_b| > 1e-6`) due to PyPhi's partition-order short-circuiting.

## Explicit Controls

- **C1 (`CONST_0` inert baseline):** All-zero constant networks at `eps in {0.0, 0.05, 0.15}` (tested with both empty CM and `Dense_Clique` CM) must yield `max(0, Phi_4) == 0.0` and `unique_full_core == 0.0` on 100% of reachable states.
- **C2 (Boolean & Walsh-Hadamard algebra check):** Exact programmatic verification that `OR(1-x) == 1 - AND(x)`, `NOR(1-x) == 1 - NAND(x)`, and Parseval's identity `sum_S hat{f}(S)^2 == 1.0` (within `1e-12`) hold for all 7 pure gates across `k in {1, 2, 3}`.
- **C3 (Self-loop-free singleton check):** Every 1-node subset `{i}` across a representative slice of all 4 topologies yields `sia.phi == 0.0` on 100% of reachable states.
