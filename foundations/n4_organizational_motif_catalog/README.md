# n=4 Organizational Motif Catalog: Do 4-Agent Organizations Decompose Into Triads or Fuse? (`IIT_4_0_2026`)

This study tests whether $n = 4$ organizations are built out of triads or fuse into irreducible 4-node complexes. It covers 8 canonical directed $n = 4$ motifs × 3 node-logic families (`AND`, `MAJ`, `XOR`) at $\epsilon = 0.05$, with all 16 states weighted by the exact stationary distribution $\pi$ (24 cells, 74 s total runtime).

## Motifs
1. `star_1algo_3humans`: S reads H1, H2, H3 and broadcasts to all three.
2. `dual_mediators_parallel`: W, C → S1, S2 → W, C.
3. `serial_chain_closed`: W → S1 → C → S2 → W.
4. `ring_4_bidirectional`: W–S1–C–S2–W, each node reads 2 neighbors.
5. `hub_plus_peer_link`: star plus H1 ↔ H2.
6. `hierarchical_tree_3level`: H1, H2 → S1 → S2 → H1, H2.
7. `feedforward_diamond_with_return`: W → S1, S2 → C → W.
8. `complete_k4_all_to_all`: every node reads the other three.

**Logic conventions:** `AND` is the conjunction of a node's inputs and `XOR` their parity. `MAJ` is the majority of the inputs; a node with one input copies it. A node with an even in-degree above 1 also reads its own previous state as a tie-breaking voter, following the lab's majority-ring convention.

**Catalog redundancy (verified by exhaustive permutation):** `dual_mediators_parallel` ≅ `ring_4_bidirectional` (both are the 4-cycle C4; permutation (0,2,1,3)), and `hierarchical_tree_3level` ≅ `feedforward_diamond_with_return` (permutation (1,2,3,0)). The 8 named motifs therefore contain **6 distinct directed motifs**, and each isomorphic pair gives identical results in all 3 logics.

## Measures per cell
- Exact stationary $\pi$, $\mathbb{E}_\pi[\varphi_s^{\text{micro}}]$.
- Stationary mass of the dominant micro complex (`Substrate.complexes`) by size: n=4, n=3, n=2, n=1, 0.
- Full CES $\mathbb{E}_\pi[\Phi]$ and $\mathbb{E}_\pi[|D|]$. Note that `analyze(compute="full")` also returns distinctions and relations for $\varphi_s = 0$ reducible candidate systems, so $\mathbb{E}_\pi[\Phi]$ can be large where no complex exists.
- `pyphi.macro.complexes`: strict `TRUE_MACRO` mass (sprint convention), tie-inclusive mass (states with unresolved `.ties` whose best candidate is a multi-unit system with $\varphi$ above micro), $\mathbb{E}_\pi[\varphi_s^{\text{macro}}]$, and the dominant macro partition.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
