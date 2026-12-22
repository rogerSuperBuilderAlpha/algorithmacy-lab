# $n = 5$ Organizational Architectures: Triadic Decomposition vs $n = 5$ Fusion ($\epsilon = 0.05$, `IIT_4_0_2026`)

Wave 116 extends the Wave 109 $n = 4$ motif catalog to five agents (32 micro states). It asks when a 5-agent organization splits into triadic ($n = 3$) main complexes, fuses into one unified $n = 5$ complex, or collapses into dyads or nothing.

## Design
Six directed $n = 5$ motifs × three gate logics (`AND`, `MAJ`, `XOR`) = 18 cells. Every cell uses the exact stationary distribution $\pi$ over all 32 states.

| motif | nodes (index order) | edges |
|---|---|---|
| `star_1algo_4humans` | S, H1, H2, H3, H4 | S ↔ each Hi |
| `two_triads_shared_human` | H1, S1, H2, S2, H3 | mediator triads (H1, S1, H2) and (H2, S2, H3): H1,H2 → S1 → H1,H2 and H2,H3 → S2 → H2,H3 |
| `bipartite_k23` | S1, S2, H1, H2, H3 | each Si ↔ each Hj |
| `ring_5_bidirectional` | N0..N4 | Ni ↔ N(i+1) |
| `serial_chain_5_closed` | N0..N4 | Ni → N(i+1) |
| `hierarchy_1_2_2_loop` | S0, S1, S2, H1, H2 | S0 ↔ S1, S0 ↔ S2, S1 ↔ H1, S2 ↔ H2, H1 → S0, H2 → S0 |

All 15 pairs of motifs are non-isomorphic as directed graphs (checked with `networkx.is_isomorphic`). The bidirectional ring and the serial chain share the same underlying undirected graph, but they are different as directed graphs.

## Logic conventions
- `AND`: conjunction of the node's inputs.
- `XOR`: parity of the node's inputs.
- `MAJ`: majority of the node's inputs. With one input it copies that input. With an even in-degree above 1, the node's own previous state is added as a tie-breaking voter (the Wave 109 convention), and that self-edge is added to the connectivity matrix.
- On the serial chain every node has one input, so all three logics reduce to the same noisy copy. The three serial-chain cells are therefore identical.

## Measures
- `Substrate.complexes` on all 32 states: the stationary mass of states whose largest micro complex has size 5, 4, 3, 2, 1 or 0; the node membership of triadic and tetradic complexes; and the dominant partition.
- $\mathbb{E}_\pi[\varphi_s]$ of the largest complex, and $\mathbb{E}_\pi[\varphi_s]$ of the full 5-node system (`System.sia().phi`).
- Full CES $\mathbb{E}_\pi[\Phi]$ (`pyphi.analyze(compute="full")`) on all 32 states of every cell.
- `pyphi.actual.account` on the top 3 stationary states of each cell, each paired with its most likely successor.

## Layout
- `FINDINGS.md`, `study.py`, `test_study.py`, `results/summary.json`.
- Source script: `scripts/wave116_n5_organizational_motifs.py`. Figure: `results/figures/fig62_n5_organizational_motifs.png` (sprint workspace, not committed here).
