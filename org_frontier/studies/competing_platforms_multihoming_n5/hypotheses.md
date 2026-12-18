# Pre-registered Hypotheses — Competing Platforms and Multi-Homing at n = 5

**Study directory:** `org_frontier/studies/competing_platforms_multihoming_n5/`  
**Branch:** `study/dec17-competing-platforms-n5`  
**Date pre-registered:** 2026-12-17 (Commit 1, prior to running the main sweep)  
**Oracle:** Exact IIT-4.0 PyPhi (`b78d0e342`, `pyphi.new_big_phi.sia` and `pyphi.new_big_phi.irreducible_complexes`, deterministic TPMs with exact flip-test connectivity matrix `cm`, Python 3.13 with one-file stub `graphillion`).

## 1. Research Question

How do **multi-homing** (single-homing, partial bridge multi-homing, and full multi-homing) and **cross-platform algorithmic coupling** (`S1 <-> S2`) jointly determine:
1. whether a 5-node two-platform ecosystem (`P1, P2, P3, S1, S2`) becomes irreducibly integrated as a whole (`Φ_whole > 0`),
2. whether the competing platforms' own dyad `{S1, S2}` captures the global maximal complex,
3. whether a single platform absorbs its parties into a sub-ecosystem complex, and
4. whether platform rule differentiation (monotone `AND/OR/MAJ` vs parity `XOR`) amplifies or suppresses 5-node integration?

This extends `org_frontier/threads/competing_platforms` (`n = 4`, identical vs differentiated platforms) and `org_frontier/threads/two_hubs` (`n = 5`, two hubs beating the single-hub size limit) to a full factorial `n = 5` design across homing topology, cross-platform coupling, and platform/party rules.

## 2. System Specification (180 Main Systems + Controls)

Nodes (little-endian): `0: P1`, `1: P2`, `2: P3`, `3: S1`, `4: S2`.

### Homing Regimes × Cross-Platform Coupling (6 Regimes)
1. **Single-homing (`SH`)**: `P1' = S1`, `P2' = S1`, `P3' = S2`; `S1` reads `{P1, P2}`, `S2` reads `{P3}` (identity on `P3`).
   - `SH_indep` (3 systems): `S1 ∈ {AND, OR, XOR}`, no `S1 <-> S2` edge.
   - `SH_coupled` (9 systems): `S1_base ∈ {AND, OR, XOR}`, `S2_base = P3`, coupled via `op ∈ {AND, OR, XOR}` so `S1' = op(S1_base, S2)`, `S2' = op(S2_base, S1)`.
2. **Partial multi-homing (`PM`)**: `P1' = S1`, `P2' = r_P2(S1, S2)` (bridge party), `P3' = S2`; `S1` reads `{P1, P2}`, `S2` reads `{P2, P3}`.
   - 6 platform pairs `(S1_base, S2_base) ∈ {(AND,AND), (OR,OR), (XOR,XOR), (AND,OR), (AND,XOR), (OR,XOR)}` × 3 bridge rules `r_P2 ∈ {AND, OR, XOR}`.
   - `PM_indep` (18 systems): no `S1 <-> S2` edge.
   - `PM_coupled` (54 systems): coupled via `op ∈ {AND, OR, XOR}`.
3. **Full multi-homing (`FM`)**: all three parties `P1, P2, P3` read `{S1, S2}`; `S1` and `S2` each read `{P1, P2, P3}`.
   - 6 platform pairs `(S1_base, S2_base) ∈ {(AND,AND), (MAJ,MAJ), (XOR,XOR), (AND,OR), (MAJ,XOR), (AND,XOR)}` × 4 party profiles: `hom_AND` (all `S1&S2`), `hom_OR` (all `S1|S2`), `hom_XOR` (all `S1^S2`), `het_AOX` (`P1=S1&S2, P2=S1|S2, P3=S1^S2`).
   - `FM_indep` (24 systems): no `S1 <-> S2` edge.
   - `FM_coupled` (72 systems): coupled via `op ∈ {AND, OR, XOR}`.

### Exact Measures (Evaluated Over ALL Reachable States)
For every system, we enumerate every reachable state `x` and call `pyphi.new_big_phi.irreducible_complexes(net, x)` (which evaluates `sia` on every reachable subsystem, including the full 5-node system, without silently dropping ties).
- `whole_phi_max`, `whole_phi_mean`: max and mean of `max(0, Φ_whole(x))` over all reachable states; `whole_triadic = (whole_phi_max > 1e-9)`.
- `global_mc_phi`: maximum `Φ` across all irreducible complexes and all reachable states.
- `global_top_ties`: set of all node subsets achieving `Φ >= global_mc_phi - 1e-9` in at least one reachable state.
- **Capture classifications** (based on `global_top_ties`):
  - `s1s2_in_top` / `s1s2_unique`: `{S1, S2}` is in `global_top_ties` / is the sole element of `global_top_ties`.
  - `single_platform_in_top` / `single_platform_unique`: a single-platform cluster (containing exactly one of `{S1, S2}` and ≥ 1 party) is in `global_top_ties` / all elements of `global_top_ties` are single-platform clusters.
  - `full_ecosystem_in_top` / `full_ecosystem_unique`: `{P1, P2, P3, S1, S2}` is in `global_top_ties` / is the sole element of `global_top_ties`.

## 3. Explicit Controls

- **C1 (Disconnected / Inert Null Control):**
  1. On all 3 `SH_indep` systems (where `{P1, P2, S1}` and `{P3, S2}` have zero cross-edges), `whole_phi_max == 0.0` across 100% of reachable states, and zero irreducible complexes span both disconnected components.
  2. On an inert-platforms control (`S1' = 0, S2' = 0`, `P1'=S1, P2'=S1, P3'=S2`), `whole_phi_max == 0.0` and `irreducible_complexes` is empty in every reachable state.
- **C2 (Node-Relabeling Symmetry Control):**
  On two symmetric test systems — (a) `FM_indep` with `(MAJ, MAJ)`, `het_AOX` under `(S1 ↔ S2)` swap, and (b) `PM_coupled` with `(AND, AND)`, `r_P2 = XOR`, `op = OR` under simultaneous `(P1 ↔ P3, S1 ↔ S2)` swap — `whole_phi_max`, `global_mc_phi`, and the relabeled `global_top_ties` set MUST match identically to within `1e-9`. (Any divergence in PyPhi's single-return `maximal_complex()` is logged in the PyPhi upstream audit.)

## 4. Pre-Registered Hypotheses

- **H1 (Single-homing absorption and coupling threshold):**
  Under `SH_indep`, 3/3 systems have single-platform clusters in `global_top_ties` and 0/3 are 5-node irreducible. Adding direct cross-platform coupling (`SH_coupled`) yields 5-node irreducibility (`whole_triadic`) in ≥ 3/9 systems and places `{S1, S2}` in `global_top_ties` in ≥ 3/9 systems.
- **H2 (Partial multi-homing via bridge party `P2`):**
  In `PM_indep` (no `S1 <-> S2` edge), bridging through `P2` alone produces 5-node irreducibility in ≥ 25% of systems (≥ 5/18), and `r_P2 = XOR` achieves a strictly higher 5-node irreducibility rate than monotone bridge rules (`r_P2 ∈ {AND, OR}`).
- **H3 (Full multi-homing and party heterogeneity):**
  In `FM_indep`, the 5-node irreducibility rate is strictly higher than in `PM_indep`, and heterogeneous party rules (`het_AOX`) achieve a strictly higher 5-node irreducibility rate than homogeneous party rules (`hom_AND`, `hom_OR`, `hom_XOR`).
- **H4 (Platform differentiation vs identical substitutes at `n = 5`):**
  Across uncoupled multi-homed systems (`PM_indep ∪ FM_indep`, 42 systems), differentiated platform pairs (`S1_base ≠ S2_base`) achieve both a strictly higher 5-node irreducibility rate and a strictly higher mean `whole_phi_max` than identical platform pairs (`S1_base == S2_base`).
- **H5 (Cross-platform coupling drives `{S1, S2}` maximal-complex capture):**
  Across all three homing regimes combined, direct `S1 <-> S2` coupling strictly increases `s1s2_in_top` rate compared to uncoupled systems (`coupled > indep`), and `s1s2_in_top` holds in ≥ 30% of all coupled systems (`SH_coupled ∪ PM_coupled ∪ FM_coupled`).
- **H6 (Parity rules boost 5-node integration over purely monotone rules):**
  Across all multi-homed systems (`PM ∪ FM`, 168 systems), systems containing at least one `XOR` rule (in `S1_base`, `S2_base`, or coupling `op`) achieve a strictly higher 5-node irreducibility rate than purely monotone (`AND/OR/MAJ`) systems.
- **H7 (Full 5-node ecosystem rarely wins uniquely as the maximal complex):**
  Among all systems that achieve 5-node irreducibility (`whole_triadic == True`), the full 5-node ecosystem `{P1, P2, P3, S1, S2}` is the *unique* global maximal complex (`full_ecosystem_unique == True`) in strictly fewer than 25% of cases.
