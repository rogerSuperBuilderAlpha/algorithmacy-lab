# PyPhi 2.0 Study: Spatial 2D Lattices, Tori, and Möbius Heterarchies

This study compares open planar grids, periodic tori, a grid with a one-way capital, Klein-twisted tori, and the one-dimensional Möbius benchmark. The primary formalism is IIT_4_0_2026 on PyPhi PR #187 (404a74b81, version 2.0.0rc5.dev1374+g404a74b81).

## Design

| n | Rows x columns | Interior-dissent cell | Whole-system solver | Complex analysis |
|---|---|---|---|---|
| 6 | 2 x 3 | (1, 1), unit 4 | EXACT | maximal_complex() and complexes() |
| 9 | 3 x 3 | (1, 1), unit 4 | EXACT | not computed |
| 16 | 4 x 4 | (2, 2), unit 10 | UPPER_BOUND | not computed |

Rows and columns are zero-based, and cell (r, c) is unit r * C + c. Every unit reads itself, and duplicate inputs are removed. The 2 x 3 grid has no cell surrounded on all four sides; its designated interior cell (1, 1) lies on the boundary.

- open_2d_grid: cell (r, c) reads itself and every existing von Neumann neighbor (r + 1, c), (r - 1, c), (r, c + 1), and (r, c - 1). Fan-in is 3 at corners, 4 at edges, and 5 in the interior.
- periodic_2d_torus: the same four neighbors wrap around in both dimensions. With two rows, the upper and lower neighbors are the same cell and count once, giving fan-in 4. The 3 x 3 and 4 x 4 tori have fan-in 5.
- grid_with_one_way_capital: the open grid, except that corner unit 0 reads only itself. Its neighbors (0, 1) and (1, 0) still read it. A supplementary control places the capital at (R // 2, C // 2).
- twisted_2d_mobius_torus: vertical neighbors wrap as on the torus. Horizontal wrap-around across the seam between columns C - 1 and 0 maps row r to R - 1 - r in both directions. This surface is a Klein bottle and has the same fan-in as the untwisted torus.
- 1d_mobius_benchmark: unit u reads (u, (u + 1) mod n, (u + n // 2) mod n).

deliberative_parity outputs the XOR of all distinct inputs. conformist_majority outputs the strict majority, including the unit's own input; an equal number of zeros and ones makes the unit retain its own state. Each output flips independently with probability epsilon = 0.05.

consensus is the all-1 state. corner_dissent sets unit 0 to 0, and interior_dissent sets the cell listed above to 0. All other units remain 1. The same coordinate labels apply to every architecture, including the 1D benchmark. Only these three selected states are evaluated, not the full state space. Some consensus states are not fixed points because an even number of inputs that are all 1 has even parity.

The primary experiment contains 90 evaluations (3 sizes x 5 architectures x 2 mechanisms x 3 states). All 90 are repeated under IIT_4_0_2023 because epsilon < 0.1. Two supplementary controls are also run under both formalisms: directed three-parent versions of the four 2D architectures (144 evaluations), and a center capital (36 evaluations). In the directed control, each cell reads itself, (r + 1, c), and (r, c + 1), using the same boundaries as the corresponding primary architecture. The 1D benchmark is not duplicated in this control.

Probes showed that the full von Neumann grids at n = 16 usually complete in well under one second per case, so they remain the primary experiment at every size. At n = 6 and n = 9, PyPhi resolves specified-state ties normally. At n = 16, the script stops before a specified-state tie escalates to composition and stores null. Each system evaluation also has a time limit of 6 seconds, and n = 6 complex analysis has a limit of 10 seconds. No evaluation timed out in the reference run. The script runs in a single process and clears PyPhi caches after each evaluation. big_phi is not computed.

The stored field certified_or_exhaustive follows earlier campaign studies: it is true when the evaluation completed and PyPhi's specified_state_certified field is not false. In these UPPER_BOUND evaluations, PyPhi returns None for specified_state_certified. UPPER_BOUND results may depend on a partition that is not globally minimal.

## Structure

Bipartiteness refers to the undirected graph after removing self-loops. The parity nullity is the dimension of the kernel over GF(2) of the transition matrix under deliberative parity.

| n | Architecture | Directed edges excluding self | Fan-in values | Bipartite excluding self | Parity nullity | Strongly connected |
|---|---|---|---|---|---|---|
| 6 | open_2d_grid | 14 | 3, 4 | yes | 2 | yes |
| 6 | periodic_2d_torus | 18 | 4 | no | 1 | yes |
| 6 | grid_with_one_way_capital | 12 | 1, 3, 4 | yes | 1 | no |
| 6 | twisted_2d_mobius_torus | 18 | 4 | yes | 1 | yes |
| 6 | 1d_mobius_benchmark | 12 | 3 | yes | 0 | yes |
| 9 | open_2d_grid | 24 | 3, 4, 5 | yes | 0 | yes |
| 9 | periodic_2d_torus | 36 | 5 | no | 4 | yes |
| 9 | grid_with_one_way_capital | 22 | 1, 3, 4, 5 | yes | 0 | no |
| 9 | twisted_2d_mobius_torus | 36 | 5 | no | 4 | yes |
| 9 | 1d_mobius_benchmark | 18 | 3 | no | 0 | yes |
| 16 | open_2d_grid | 48 | 3, 4, 5 | yes | 4 | yes |
| 16 | periodic_2d_torus | 64 | 5 | yes | 0 | yes |
| 16 | grid_with_one_way_capital | 46 | 1, 3, 4, 5 | yes | 3 | no |
| 16 | twisted_2d_mobius_torus | 64 | 5 | no | 0 | yes |
| 16 | 1d_mobius_benchmark | 32 | 3 | no | 0 | yes |

The twist breaks bipartiteness of the torus only on the 4 x 4 grid among the tested sizes. On the 2 x 3 grid, the untwisted torus contains odd cycles around each row, while the twist makes the graph bipartite. On the 3 x 3 grid, both tori are nonbipartite.

## Primary Results under IIT_4_0_2026

Each cell lists phi_s / partition_score. PyPhi selects the partition with the smallest normalized partition_score. A null partition_score on a computed row means that PyPhi returned no partition because the system is structurally reducible. "unresolved" means that the evaluation stopped before tie escalation; both values are stored as null.

### Deliberative parity

| n | Architecture | consensus | corner_dissent | interior_dissent |
|---|---|---|---|---|
| 6 | open_2d_grid | 0.4440 / 0.02548 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | periodic_2d_torus | 0.4440 / 0.07018 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 6 | twisted_2d_mobius_torus | 0.4440 / 0.06350 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | 1d_mobius_benchmark | 0.4440 / 0.09724 | 0.4440 / 0.09724 | 0.4440 / 0.09724 |
| 9 | open_2d_grid | 0.6660 / 0.04169 | 0.6660 / 0.04169 | 0.6660 / 0.04169 |
| 9 | periodic_2d_torus | 0.2313 / 0.00578 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 9 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 9 | twisted_2d_mobius_torus | 0.2891 / 0.00578 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 9 | 1d_mobius_benchmark | 0.6660 / 0.05075 | 0.6660 / 0.05075 | 0.6660 / 0.05075 |
| 16 | open_2d_grid | unresolved | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 16 | periodic_2d_torus | 1.1840 / 0.01988 | 1.1840 / 0.01988 | 1.1840 / 0.01988 |
| 16 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 16 | twisted_2d_mobius_torus | 1.1840 / 0.01896 | 1.1840 / 0.01896 | 1.1840 / 0.01896 |
| 16 | 1d_mobius_benchmark | 1.1840 / 0.01132 | 1.1840 / 0.01132 | 1.1840 / 0.01132 |

### Conformist majority

| n | Architecture | consensus | corner_dissent | interior_dissent |
|---|---|---|---|---|
| 6 | open_2d_grid | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | periodic_2d_torus | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 6 | twisted_2d_mobius_torus | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | 1d_mobius_benchmark | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 9 | open_2d_grid | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 9 | periodic_2d_torus | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 9 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 9 | twisted_2d_mobius_torus | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 9 | 1d_mobius_benchmark | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 16 | open_2d_grid | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 16 | periodic_2d_torus | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 16 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 16 | twisted_2d_mobius_torus | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 16 | 1d_mobius_benchmark | 0.0000 / 0.00000 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |

For the unresolved 4 x 4 open-grid consensus case, all 5 pre-escalation candidate readings have phi_s = 0.28456980 and partition_score = 0.0018359342. These candidate values are not reported as the final result, because composition analysis can return a null result if the tied readings have nonisomorphic structures. Allowing escalation exceeded a 5-second probe limit. The same case is unresolved under IIT_4_0_2023.

## Complexes at n = 6

| Mechanism | Architecture | consensus | corner_dissent | interior_dissent |
|---|---|---|---|---|
| deliberative_parity | open_2d_grid | [0,1,2,3,4,5] (0.4440) | none | none |
| deliberative_parity | periodic_2d_torus | [0,1,2,3,4,5] (0.4440) | none | none |
| deliberative_parity | grid_with_one_way_capital | [1,2,3,4,5] (0.3700); [0] (0.0740) | [1,2,3,4,5] (0.3700); [0] (0.0740) | [0] (0.0740) |
| deliberative_parity | twisted_2d_mobius_torus | [0,1,2,3,4,5] (0.4440) | none | none |
| deliberative_parity | 1d_mobius_benchmark | [0,1,2,3,4,5] (0.4440) | [0,1,2,3,4,5] (0.4440) | [0,1,2,3,4,5] (0.4440) |
| deliberative_parity | grid_with_one_way_center_capital | [0,1,2,3,5] (0.3700); [4] (0.0740) | [4] (0.0740) | [0,1,2,3,5] (0.3700); [4] (0.0740) |
| conformist_majority | open_2d_grid | none | [1] (0.0740); [3] (0.0740) | [1] (0.0740); [3] (0.0740); [5] (0.0740) |
| conformist_majority | periodic_2d_torus | none | [1] (0.0740); [2] (0.0740); [3] (0.0740) | [1] (0.0740); [3] (0.0740); [5] (0.0740) |
| conformist_majority | grid_with_one_way_capital | [0] (0.0740) | [0] (0.0740); [1] (0.0740); [3] (0.0740) | [0] (0.0740); [1] (0.0740); [3] (0.0740); [5] (0.0740) |
| conformist_majority | twisted_2d_mobius_torus | none | [1] (0.0740); [3] (0.0740); [5] (0.0740) | [1] (0.0740); [3] (0.0740); [5] (0.0740) |
| conformist_majority | 1d_mobius_benchmark | none | [3] (0.0740); [5] (0.0740) | [1] (0.0740); [3] (0.0740) |
| conformist_majority | grid_with_one_way_center_capital | [4] (0.0740) | [1] (0.0740); [3] (0.0740); [4] (0.0740) | [1] (0.0740); [3] (0.0740); [4] (0.0740); [5] (0.0740) |

The table lists every complex with positive phi, largest first. An empty list is shown as none.

## Comparison with IIT_4_0_2023

Deliberative parity. Each cell lists phi_s / partition_score.

| n | Architecture | consensus | corner_dissent | interior_dissent |
|---|---|---|---|---|
| 6 | open_2d_grid | 0.4586 / 0.02548 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | periodic_2d_torus | 1.3334 / 0.07018 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 6 | twisted_2d_mobius_torus | 1.3334 / 0.06350 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 6 | 1d_mobius_benchmark | 2.0421 / 0.09724 | 2.0421 / 0.09724 | 2.0421 / 0.09724 |
| 9 | open_2d_grid | 1.7508 / 0.04169 | 1.7508 / 0.04169 | 1.7508 / 0.04169 |
| 9 | periodic_2d_torus | 0.2313 / 0.00578 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 9 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 9 | twisted_2d_mobius_torus | 0.2891 / 0.00578 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 9 | 1d_mobius_benchmark | 2.3344 / 0.05075 | 2.3344 / 0.05075 | 2.3344 / 0.05075 |
| 16 | open_2d_grid | unresolved | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 16 | periodic_2d_torus | 3.2605 / 0.01988 | 3.2605 / 0.01988 | 3.2605 / 0.01988 |
| 16 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 16 | twisted_2d_mobius_torus | 3.2605 / 0.01896 | 3.2605 / 0.01896 | 3.2605 / 0.01896 |
| 16 | 1d_mobius_benchmark | 1.6302 / 0.01132 | 1.6302 / 0.01132 | 1.6302 / 0.01132 |

Conformist majority gives phi_s = 0 in 45/45 comparison evaluations. The two formalisms agree on whether each completed primary evaluation has positive phi_s. Partition scores match in 90/90 paired evaluations, and phi_s differs in 21/90.

## Supplementary Controls

Directed three-parent grids under deliberative parity and IIT_4_0_2026. Each cell lists phi_s / partition_score.

| n | Architecture | consensus | corner_dissent | interior_dissent |
|---|---|---|---|---|
| 6 | open_2d_grid | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 6 | periodic_2d_torus | 0.4440 / 0.10748 | 0.4440 / 0.10748 | 0.4440 / 0.10748 |
| 6 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 6 | twisted_2d_mobius_torus | 0.4440 / 0.09724 | 0.4440 / 0.09724 | 0.4440 / 0.09724 |
| 9 | open_2d_grid | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 9 | periodic_2d_torus | 0.6660 / 0.01956 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 9 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 9 | twisted_2d_mobius_torus | 0.6660 / 0.03314 | 0.0000 / 0.00000 | 0.0000 / 0.00000 |
| 16 | open_2d_grid | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 16 | periodic_2d_torus | 1.1840 / 0.01761 | 1.1840 / 0.01761 | 1.1840 / 0.01761 |
| 16 | grid_with_one_way_capital | 0.0000 / null | 0.0000 / null | 0.0000 / null |
| 16 | twisted_2d_mobius_torus | 1.1840 / 0.01806 | 1.1840 / 0.01806 | 1.1840 / 0.01806 |

The directed open grid is acyclic apart from self-loops, and removing the reciprocal connections makes every directed open-grid and directed-capital evaluation reducible. Across both formalisms, conformist majority gives phi_s = 0 in 72/72 directed-control evaluations. The center-capital control gives whole-system phi_s = 0 in 36/36 evaluations across both formalisms. At n = 6 under deliberative parity, flipping the capital itself leaves the other five units as a complex, while flipping the other designated dissent location destroys that complex.

## Interpretation

Corner and interior dissent give the same whole-system phi_s and partition_score in every primary condition. They differ only in the local complexes of some cases at n = 6.

Under deliberative parity, positive integration occurs exactly when the current state lies in the image of the GF(2) parity map, among all 35 completed primary cases on strongly connected graphs (0 mismatches). Membership in the image is insufficient for the one-way capital: it gives whole-system phi_s = 0 in 18/18 primary evaluations, including 8 deliberative cases whose state lies in the parity image, because the capital receives no feedback.

At n = 6, the open grid and both tori are integrated at consensus and lose every positive complex under either dissent. Only the 1D Möbius benchmark preserves integration under dissent. At n = 9, the open grid and the 1D benchmark survive both dissent locations, while both tori collapse under dissent. At n = 16, both tori and the 1D benchmark survive both dissent locations, while the open grid collapses under both.

The twisted and untwisted tori agree on which primary states are integrated. Among the primary von Neumann surfaces, twisting lowers the positive partition_score at n = 6 and n = 16 and leaves it unchanged at n = 9. At n = 9 consensus, twisting raises phi_s from 0.2313 to 0.2891. In the directed control, twisting raises phi_s at n = 9 consensus and raises the partition_score at n = 9 and n = 16.

Under IIT_4_0_2026, several positive cases share the same phi_s because the 2026 value is bounded by the system's intrinsic information. IIT_4_0_2023 and the normalized partition_score distinguish those cases. At n = 6, the 1D benchmark has the highest positive partition_score and the highest 2023 phi_s. At n = 16, both reciprocal tori have higher partition scores than the 1D benchmark, and their 2023 phi_s is twice as large. Conformist majority never integrates a whole system in the primary experiment; its only surviving complexes at n = 6 are singletons.

## Reproduction

    /tmp/venv-pyphi-pr187/bin/python org_frontier/studies/pyphi2_spatial_2d_lattice_vs_torus_vs_mobius/study.py
    /tmp/venv-pyphi-pr187/bin/python ci/run_pyphi2_campaign.py --pattern pyphi2_spatial_2d_lattice_vs_torus_vs_mobius

Run both commands from the repository root. The reference results are in results/summary.json.
