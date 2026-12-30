# PyPhi 2.0 Study: Watts-Strogatz Small-World Rewiring Curve (n = 6, 16, 20)

This study sweeps deterministic Watts-Strogatz shortcut rewiring over p_rewire in {0.0, 0.1, 0.25, 0.5, 0.75, 1.0} on strongly connected directed rings with constant fan-in = 4 (each unit listens to itself and three parents, starting from local neighbors {(u - 1) mod n, (u + 1) mod n, (u + 2) mod n}). Holding fan-in constant removes degree-dilution confounds and isolates how shortcut rewiring changes integrated information under IIT 4.0 (2026).

## Design

- Sizes and solvers: n = 6 with mip_search = "EXACT", and n = 16, 20 with mip_search = "UPPER_BOUND" under IIT_4_0_2026 on PyPhi PR #187 (404a74b81).
- Realizations: 1 canonical ring at p_rewire = 0.0 and 4 deterministic strongly connected seeded realizations per nonzero p_rewire (126 realization evaluations, 252 sia() calls total).
- Dynamics: conformist Ising (logistic alignment) and deliberative parity (noisy XOR with a 0.04 + 0.002*u self-bias that breaks exact GF(2) coset cause-state ties at large n).
- States: unanimous consensus d = 0 and single-unit dissent d = 1.
- Graph metrics: mean directed shortest-path length L, mean undirected clustering coefficient C, small-world ratio (C / C0) / (L / L0), and GF(2) adjacency nullity.

## Headline Findings

1. All 126/126 realization evaluations (252/252 sia() calls) are certified (specified_state_certified = True) with zero errors.
2. Under conformist Ising, shortcut rewiring degrades unanimous integration at every size: the unrewired ring (p = 0.0) peaks at 0.09838 (n = 6), 0.01027 (n = 16), and 0.00307 (n = 20), while full rewiring (p = 1.0) drops phi_s by 3.4x to 10.2x (0.02860, 0.00101, 0.00044). Single-unit dissent (d = 1) collapses to exact 0.00000 in 63/63 conformist runs.
3. Under deliberative parity, shortcut rewiring rescues single-unit dissent (d = 1) by breaking the local ring's GF(2) degeneracy (nullity drops from 3.00 to 1.00):
   - At n = 16, mean phi_s(d = 1) rises from 0.00000 at p = 0.0 to an interior small-world peak of 0.33139 (50% positive) at p = 0.25 (L drops from 3.000 to 2.498 while C remains 0.415), then declines to 0.14562 at p = 1.0.
   - At n = 20, mean phi_s(d = 1) rises from 0.00000 at p = 0.0 to an interior peak of 0.35299 (75% positive, mean nullity 1.00) at p = 0.50 (L drops from 3.684 to 2.579), then declines 5.0x to 0.06993 at p = 1.0.
   - At n = 6, the local ring is algebraically degenerate even at d = 0 (0.00000), and rewiring lifts mean phi_s to 0.40833 (d = 0) and 0.33838 (d = 1, 75% positive) at p = 1.0.
4. Across all scales, deliberative parity outperforms conformist Ising on unanimous consensus by 31.2x at n = 16 (0.32075 vs 0.01027) and 85.9x at n = 20 (0.26330 vs 0.00307) on the ring, and by 24.5x to 245.8x across rewired graphs.

## Reproduction

```bash
python org_frontier/studies/pyphi2_small_world_rewiring_curve/study.py
python ci/run_pyphi2_campaign.py --pattern pyphi2_small_world_rewiring_curve
```
