# When Competing Platforms Couple, They Hijack the Ecosystem — Even Under Full Multi-Homing

In a five-node ecosystem with three parties (`P1, P2, P3`) and two competing platforms (`S1, S2`), conventional intuition says multi-homing weakens platform lock-in. Exact IIT-4.0 calculations across **180** five-node systems (`org_frontier/studies/competing_platforms_multihoming_n5/`) show a sharper split: **multi-homing integrates the whole ecosystem only if the platforms do not directly couple to each other.** The moment the two platforms engage in direct algorithmic coupling (`S1 <-> S2` rivalry, arbitrage, or spillover), the `{S1, S2}` dyad captures the dominant complex — even when every human party uses both platforms.

## What We Tested

We evaluated every reachable state of 180 deterministic `n = 5` systems using exact IIT-4.0 PyPhi (`b78d0e342`, `irreducible_complexes`, Python 3.13 with a one-file `graphillion` stub) across six regimes:
- **Single-homing (`SH`):** `{P1, P2}` use `S1` and `{P3}` uses `S2` (3 independent, 9 `S1 <-> S2` coupled).
- **Partial multi-homing (`PM`):** bridge party `P2` uses both platforms (18 independent, 54 coupled).
- **Full multi-homing (`FM`):** all three parties interact with both platforms under homogeneous (`hom_AND`, `hom_OR`, `hom_XOR`) or heterogeneous (`het_AOX`) party rules (24 independent, 72 coupled).

Both controls passed (`C1` disconnected/inert null control; `C2` node-relabeling symmetry control). Five of seven pre-registered hypotheses were supported and two were informatively refuted (`H1 S, H2 S, H3 R, H4 R, H5 S, H6 S, H7 S`).

## The Four Main Results

1. **Direct `S1 <-> S2` coupling flips `{S1, S2}` capture from 0% to 77%.**
   In uncoupled ecosystems (`SH_indep`, `PM_indep`, `FM_indep`), the platform dyad `{S1, S2}` appeared in the global maximal complex **0/45 (0.0%)** times. Adding direct `S1 <-> S2` coupling pushed `{S1, S2}` into the global maximal complex in **104/135 (77.04%)** systems — and made `{S1, S2}` the *unique* global maximal complex in **44/72 (61.1%)** of fully multi-homed coupled systems (`FM_coupled`) and **16/54 (29.6%)** of partially multi-homed coupled systems (`PM_coupled`).
2. **Uncoupled multi-homing is where full-ecosystem integration actually lives.**
   Without `S1 <-> S2` coupling, adding a single bridge party `P2` (`PM_indep`) unlocked 5-node irreducibility in **10/18 (55.6%)** systems, and full multi-homing (`FM_indep`) reached **17/24 (70.8%)**. Across all 115 irreducibly integrated 5-node systems, the full 5-node ecosystem `{P1, P2, P3, S1, S2}` was the *unique* global maximal complex in only **13/115 (11.3%)** cases — and **9 of those 13** came from `FM_indep`, led by homogeneous `XOR` parties (5/6).
3. **Parity (`XOR`) rules more than double 5-node integration.**
   Across all 168 multi-homed systems, having at least one `XOR` platform or coupling rule raised 5-node irreducibility from **23/63 (36.5%)** for purely monotone (`AND/OR/MAJ`) systems to **86/105 (81.9%)**.
4. **Two surprises that refuted our predictions (`H3`, `H4`):**
   - **Homogeneous parties beat heterogeneous parties (`H3` refuted):** In `FM_indep`, homogeneous party rules achieved **14/18 (77.8%)** 5-node irreducibility (mean `Φ_whole` up to `1.6154`), whereas heterogeneous parties (`het_AOX`) dropped to **3/6 (50.0%, mean `0.1186`)**. Diverse party rules fragmented the ecosystem into smaller sub-cores.
   - **Platform differentiation raises incidence, not peak magnitude (`H4` refuted):** In uncoupled multi-homed systems, differentiated platform pairs (`S1 ≠ S2`) integrated more often (**71.4% vs 57.1%**), but identical platform pairs had higher mean `whole_phi_max` (**0.7311 vs 0.6018**), driven by the `6.0000`-bit peak of `FM_indep__S1=AND_S2=AND__hom_AND`.

## What We Found in PyPhi Itself

Running 180 `n = 5` systems surfaced 6 concrete PyPhi 4.0 upstream candidates (logged in `results/pyphi_audit.json`):
- **Silent tie-dropping in `maximal_complex()`** (`pyphi/new_big_phi/__init__.py:578–582`): **100/180 (55.6%)** systems had per-state maximal-complex ties (**365/1,606** reachable states), breaking node-relabeling invariance in `C2`.
- **`NullPhiStructure` crash on reducible states** (`pyphi/new_big_phi/__init__.py:581, 179–191`): **524** empty-complex states return `NullPhiStructure` (missing `.node_indices` and crashing `repr()`).
- **Critical `partition_scheme="GENERAL"` silent false zero at `n = 5`** (`pyphi/new_big_phi/__init__.py:350–360`): on `SH_coupled__S1=AND_S2=COPY__op=AND` state `(1,1,1,1,1)`, default `sia` returns `Φ = 2.0` while `partition_scheme="GENERAL"` silently returns `0.0`.
- **Strongly-connected reducible overhead** (`62/180` systems, `104.81 s = 8.70%` of runtime) and **0 runtime `graphillion` calls** across all 180 systems on Python 3.13.

*Full code, pre-registered hypotheses, CSV data, and PyPhi audit: [`org_frontier/studies/competing_platforms_multihoming_n5/`](../../org_frontier/studies/competing_platforms_multihoming_n5/).*
