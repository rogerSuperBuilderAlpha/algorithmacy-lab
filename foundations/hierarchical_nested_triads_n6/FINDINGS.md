# Findings: Hierarchical Composition of $n = 6$ Triads

**Wave 99A** | PyPhi `2.0.0rc5.dev206+g929093f0` | Formalism `IIT_4_0_2026` | Exact stationary analysis ($2^6 = 64$ states, automorphism-verified orbits; 147.8s total).

## Summary Table

| Architecture | $epsilon$ | Orbits | $mathbb{E}_pi[arphi_s^{	ext{mic}}]$ | $mathbb{E}_pi[arphi_s^{	ext{mac}}]$ | Lift | $mathbb{E}_pi[Phi]$ | TM (/64) | $pi_{	ext{TM}}$ | Unified $n=6$ | Modular ($<6$) | Dominant Partition (mass) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `two_isolated_triads_xor` | 0.05 | 21 | 0.0000 | 0.3851 | $infty$ | 4.645 | 48 | 99.1% | 0.0% | 99.1% | `((0, 1, 2),)` (95.0%) |
| `two_isolated_triads_xor` | 0.10 | 21 | 0.0000 | 0.3647 | $infty$ | 3.592 | 0 | 0.0% | 0.0% | 96.8% | `((0,), (1,), (2,))` (85.3%) |
| `bridged_triads_human_link` | 0.05 | 36 | 0.0057 | 0.1763 | 30.92× | **173.736** | 22 | 11.9% | 4.4% | 95.2% | `((0,), (1,))` (85.5%) |
| `bridged_triads_human_link` | 0.10 | 36 | 0.0074 | 0.2956 | **39.85×** | **106.276** | 27 | 38.5% | 0.0% | 99.2% | `((0,), (1,))` (58.0%) |
| `bridged_triads_algo_link_xor` | 0.05 | 21 | 0.1702 | 0.3249 | 1.91× | 2.086 | 16 | **81.9%** | **30.5%** | 51.4% | `((0, 1, 2),)` (51.4%) + `((0,),(1,4),(2,),(3,),(5,))` (30.5%) |
| `bridged_triads_algo_link_xor` | 0.10 | 21 | 0.1127 | 0.2461 | 2.18× | 1.624 | 4 | 12.6% | 0.0% | 67.2% | `((0,), (1,), (2,))` (54.6%) |
| `bridged_triads_algo_link_maj` | 0.05 | 21 | 0.0000 | 0.0600 | $infty$ | 49.086 | 30 | 15.0% | 0.0% | 30.6% | `((4,),)` (14.8%) + `((3, 4, 5),)` (8.3%) |
| `bridged_triads_algo_link_maj` | 0.10 | 21 | 0.0000 | 0.1429 | $infty$ | 26.447 | 23 | 20.4% | 0.0% | 54.4% | `((4,),)` (22.2%) + `((3, 4, 5),)` (15.4%) |
| `nested_meta_triad_xor` | 0.05 | 40 | 0.3403 | 0.3403 | 1.00× | 3.458 | 0 | 0.0% | **86.5%** | 0.0% | `((0,),(1,),(2,),(3,),(4,),(5,))` (86.5%) |
| `nested_meta_triad_xor` | 0.10 | 40 | 0.2253 | 0.2253 | 1.00× | 2.897 | 0 | 0.0% | **75.6%** | 0.0% | `((0,),(1,),(2,),(3,),(4,),(5,))` (75.6%) |

## Three Distinct Organizational Composition Regimes

1. **Modular Fragmentation with Relational $Phi$ Explosion (`bridged_triads_human_link` & `bridged_triads_algo_link_maj`):**
   - Coupling two triads via a **human-to-human `MAJ` bridge** keeps the organization **95.2%–99.2% modular** (fragmented into dyads and triads, with only 4.4% / 0.0% unified $n=6$ fusion), yet triggers a massive **37× explosion in full micro CES $mathbb{E}_pi[Phi]$** ($173.74$ with $2{,}882$ relations at $epsilon=0.05$; $106.28$ with $2{,}090$ relations at $epsilon=0.10$) and huge macro/micro lift ($30.9	imes$ / $39.8	imes$).
   - Coupling the two algorithms via monotone **`MAJ`** (`bridged_triads_algo_link_maj`) likewise yields **0.0% unified $n=6$ fusion** and zero whole-system micro $arphi_s$, with elevated micro $Phi$ ($49.09$ / $26.45$).

2. **Horizontal Algorithmic Macro-Fusion (`bridged_triads_algo_link_xor`):**
   - The **unique horizontal bridge** that fuses two triads into a **unified $n=6$ macro complex** (**30.5% stationary mass** at $epsilon=0.05$, $pi_{	ext{TM}} = 81.9%$, $1.91	imes$ macro/micro lift).
   - Specifically, the two algorithmic mediators `S1` (node 1) and `S2` (node 4) merge into a single coarse-grained macro unit `(1, 4)` inside the unified 6-node complex `((0,), (1, 4), (2,), (3,), (5,))`. At $epsilon=0.10$, this fusion melts back into modular 3-node complexes ($0.0%$ unified, $67.2%$ modular).

3. **Vertical Hierarchical Micro-Fusion (`nested_meta_triad_xor`):**
   - Adding a 3rd-tier executive meta-mediator `E` closing the loop across two lower triads produces the **highest whole-organization $n=6$ unity** (**86.5% at $epsilon=0.05$, 75.6% at $epsilon=0.10$, 0.0% modular**) — but with **0.0% `TRUE_MACRO`** ($mathbb{E}_pi[arphi_s^{	ext{macro}}] = mathbb{E}_pi[arphi_s^{	ext{micro}}]$, lift $= 1.00	imes$).
   - The 3-tier nested parity hierarchy is already irreducibly unified at the micro grain, leaving no room for coarse-graining to outperform the micro complex.

## Feasibility & Performance Note ($n=6$ PyPhi 2.0)

Both exact `macro.complexes` (`SearchBounds(max_constituents=3, max_update_grain=1, max_depth=1, mappings="FAMILIES", exhaustive_cap=8)`) and exact full micro CES `pyphi.analyze(..., compute="full", formalism="IIT_4_0_2026")` are fast on $n=6$ with automorphism orbit deduplication (~0.08s/orbit for full CES, ~0.2–1.0s/orbit for `macro.complexes`; 147.8s total across all 10 runs).
