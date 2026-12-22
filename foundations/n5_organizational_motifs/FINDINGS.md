# FINDINGS: $n = 5$ Organizational Architectures — Triadic Decomposition vs $n = 5$ Fusion

PyPhi 2.0 `main` `929093f0`, `IIT_4_0_2026`, $\epsilon = 0.05$. All 18 cells × 32 states were computed exactly, with 0 errors. Stationary residuals are below $10^{-14}$.

## Stationary mass by size of the largest micro complex (%)

| motif | logic | 5 | 4 | 3 | 2 | 1 | 0 (no complex) | E_π[φ largest] | E_π[φ_s full] | E_π[Φ] full CES | dominant partition |
|---|---|---|---|---|---|---|---|---|---|---|---|
| star_1algo_4humans | AND | 2.86 | 0.00 | 0.00 | 3.25 | 0.00 | 93.89 | 0.0121 | 0.0106 | 591.949 | none |
| star_1algo_4humans | MAJ | 0.00 | 7.68 | 0.00 | 0.00 | 1.35 | 90.97 | 0.0049 | 0.0000 | 1781234.289 | none |
| star_1algo_4humans | XOR | 81.45 | 0.00 | 0.00 | 0.00 | 0.00 | 18.55 | 0.0896 | 0.0896 | 1.495 | SH1H2H3H4 |
| two_triads_shared_human | AND | 0.00 | 0.00 | 0.03 | 7.45 | 0.00 | 92.52 | 0.0058 | 0.0000 | 3.267 | none |
| two_triads_shared_human | MAJ | 0.00 | 0.00 | 2.41 | 20.93 | 14.35 | 62.30 | 0.0408 | 0.0023 | 838.557 | none |
| two_triads_shared_human | XOR | 86.45 | 0.00 | 0.00 | 0.00 | 0.00 | 13.55 | 0.3199 | 0.3199 | 8.020 | H1S1H2S2H3 |
| bipartite_k23 | AND | 0.01 | 0.00 | 0.00 | 0.08 | 0.00 | 99.91 | 0.0001 | 0.0000 | 2.933 | none |
| bipartite_k23 | MAJ | 0.00 | 1.83 | 1.47 | 0.00 | 8.03 | 88.67 | 0.0104 | 0.0000 | 2103.801 | none |
| bipartite_k23 | XOR | 77.60 | 0.00 | 0.00 | 0.00 | 0.00 | 22.40 | 0.1791 | 0.1791 | 3.099 | S1S2H1H2H3 |
| ring_5_bidirectional | AND | 0.00 | 0.00 | 0.00 | 1.36 | 0.00 | 98.64 | 0.0005 | 0.0000 | 2.475 | none |
| ring_5_bidirectional | MAJ | 0.00 | 0.00 | 1.57 | 0.00 | 28.56 | 69.87 | 0.0216 | 0.0000 | 33008.278 | none |
| ring_5_bidirectional | XOR | 79.52 | 0.00 | 0.00 | 0.00 | 0.00 | 20.48 | 0.2942 | 0.2942 | 2008.028 | N0N1N2N3N4 |
| serial_chain_5_closed | AND | 100.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.3700 | 0.3700 | 5.498 | N0N1N2N3N4 |
| serial_chain_5_closed | MAJ | 100.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.3700 | 0.3700 | 5.498 | N0N1N2N3N4 |
| serial_chain_5_closed | XOR | 100.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.3700 | 0.3700 | 5.498 | N0N1N2N3N4 |
| hierarchy_1_2_2_loop | AND | 0.00 | 0.00 | 0.01 | 5.10 | 0.00 | 94.90 | 0.0043 | 0.0000 | 3.380 | none |
| hierarchy_1_2_2_loop | MAJ | 0.00 | 0.00 | 0.00 | 22.36 | 14.56 | 63.08 | 0.0375 | 0.0000 | 92362.783 | none |
| hierarchy_1_2_2_loop | XOR | 79.52 | 0.00 | 0.00 | 0.00 | 0.00 | 20.48 | 0.2942 | 0.2942 | 6.157 | S0S1S2H1H2 |

## Main results
1. **At $n = 5$, organizations rarely split into triads.** The largest stationary mass whose largest complex is triadic is 2.41% (two triads sharing a human, MAJ). Next come ring-5 MAJ (1.57%) and bipartite K2,3 MAJ (1.47%). In the shared-human design the triadic complexes are mostly `S1H2S2`, the bridge across the shared human (mass 1.19%), with `H1S1H2` and `H2S2H3` at 0.61% each. Under AND the same design has triadic complexes in only 0.03% of the mass. The hierarchy under AND has 0.01%.
2. **AND mostly has no complex at all.** For AND, 92.5–99.9% of the stationary mass has no micro complex in every motif except the serial chain. The star is a small exception, with a unified $n = 5$ complex in 2.86% of the mass. Where AND does form complexes, they are dyads. In the two-triads design, `H1S1 + S2H3` (two peripheral dyads that exclude the shared human H2) holds 6.26%. In the hierarchy, `S1H1 + S2H2` holds 5.00%.
3. **MAJ fragments into monads and dyads.** Single-node complexes are the largest complex in 1–29% of the mass. Dyads are common in the two-triads design (20.9%) and the hierarchy (22.4%). Tetradic complexes appear in the star (7.68%, the hub plus three of the four humans) and in K2,3 (1.83%, both algorithms plus two humans).
4. **XOR fuses.** Every bidirectional or mediated motif with XOR is a single unified $n = 5$ complex in 77.6–86.5% of the mass, and the rest has no complex. The two-triads design is highest at 86.45%.
5. **The closed serial chain is always a unified $n = 5$ complex (100%),** with E_π[φ] = 0.3700. Because each node has one input, all three logics are the same noisy shift register, so the fusion comes from the directed cycle and not from the logic.
6. **Ring-5 XOR and hierarchy XOR agree on system φ but not on Φ.** Their full-system `sia().phi` and largest-complex size match in all 32 states (79.52% fused, E_π[φ] = 0.2942), yet their full-CES Φ differs sharply: E_π[Φ] is 2008.03 for the ring and 6.157 for the hierarchy. At state 00000, Φ is 3126.26 vs 7.820, with 16 vs 6 distinctions and 28,863 vs 49 relations. The directed graphs are not isomorphic, so this is not a symmetry violation. It does show that scalar system φ does not determine the Φ-structure.
7. **Full-CES Φ explodes at $n = 5$ for MAJ and for ring XOR,** even where the full system is reducible. Examples: star MAJ E_π[Φ] = 1.78 × 10^6, and at 00000 Φ = 3,945,448 with 25 distinctions and 33,554,431 = 2^25 − 1 relations (the complete relation set), while `sia().phi` = 0. Hierarchy MAJ reaches E_π[Φ] = 92,363. This continues the Wave 109 relation explosion and is a property of the analytical relation count, not a crash.

## Actual causation (top stationary states)
`pyphi.actual.account` ran without error on all 54 top-state transitions. Causal shares follow the architecture. Examples:
- Star: the hub S carries 45.8% (AND) and 47.8% (XOR) of Σα at 00000.
- Two triads MAJ at 11111: S1 24.9%, S2 24.9%, H2 24.7%, H1 12.8%, H3 12.8%.
- Hierarchy XOR: S0 27.8%, S1 and S2 19.3% each, H1 and H2 16.8% each.
- Symmetric motifs (ring, serial chain) split evenly at 20% each.

## PyPhi 2.0 audit
- `Substrate.complexes` and `System.sia()` ran on all 576 states with no crashes.
- `effectively_tied` complexes appeared in 2 states of two-triads MAJ and 4 states of hierarchy MAJ. No swap or dual pair was available to test tie equivariance, so no tie bug is claimed.
- `AnalyticalRelations` (used for large structures) cannot be iterated. It raises a clear `TypeError` that points to `.materialize()`. This is documented behavior, not a bug.
- No new PyPhi 2.0 bug was found, so no reproducer was written.
