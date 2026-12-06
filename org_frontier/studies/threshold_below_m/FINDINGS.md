# Findings: hubs that need only k of their m people

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json`: 1.2.1.dev1470+gb78d0e342). Pre-registration commit 2b04ed5058cc822ff2fa85eb0d138b840454df30. All numbers from `results/results.json`. Fresh grid: 20 cells, commit noise p in {0.04, 0.14, 0.27, 0.38} x people noise q in {0.05, 0.09, 0.16, 0.26, 0.37}. For each of m = 2..5, k = 1..m and both uniform states (28 pairs), the whole network; for m = 3 and 4 also every subsystem with at least two nodes (11 and 26 per network).

| | Bar (pre-registered) | Result |
|---|---|---|
| C1 (k = m, on) whole matches the closed form, m = 2..5 | 20/20 each, 1e-6 | 20/20 each; largest difference 4.4e-15 |
| C2 people-only subsystems of the (k = m, on) networks have phi 0 | 300/300, 1e-9 | 300/300 |
| C3 hub-containing subsystems of the (k = m, on) networks match the in-context law | 440/440, 1e-9 | 440/440 |
| H1 (k = 1, off) whole = closed form, m = 2..5 | 20/20 each, 1e-6 | 20/20 each (same largest difference) |
| H2 1 < k < m, both states: whole phi 0, m = 3, 4, 5 | 240/240, 1e-9 | 240/240; largest |phi| 3.1e-17 |
| H3 (k = 1, on) and (k = m, off): whole phi 0, m = 2..5 | 160/160, 1e-9 | 160/160 |
| H4 every subsystem of the (k = 1, off) networks, m = 3, 4, matches the law (hub-containing: in-context law; people-only: 0) | 740/740, 1e-9 | 740/740; largest difference 8.0e-15 |
| H5 every subsystem of every other (k, state) network, m = 3, 4: phi 0 | 4000/4000, 1e-9 | 4000/4000; largest |phi| 3.1e-17 |

Of the 28 (m, k, state) pairs, 8 are positive: 4 are the all-on k = m hubs and 4 the all-off k = 1 hubs. The smallest positive phi anywhere in the grid is 0.0317 (the five-party hub at the noisiest cell), so the zeros are not small positive values rounded down.

## Why the zeros are not surprising (not tested here)
`threshold_hub_laws` found that with k < m, cutting one person's links costs nothing in the all-on state. The mirror says the same for the all-off state at k > 1. This study does not test that mechanism; it tests the pattern it would produce.

## Disclosure
- Before pre-registration I ran the whole network for m = 2..5, k = 1..m, both uniform states at (p, q) = (0.13, 0.07), and the all-on state for m = 2, 3, 4, k < m at four other settings (exploration; same pattern: closed-form values in the 8 positive pairs and 0 in the other 20). I also swept all 16 states of the m = 3 network at (0.1, 0.1); it printed negative phi values for non-uniform states (states the network cannot be in after one step), which this study does not test and does not explain.
- No subsystem of any k < m hub and no cell of this grid had been run before.
- A 2-cell `--quick` run (m = 4 whole networks only) was made after the pre-registration commit and before the full grid. `run.py` was committed after the run; one line of its quick output was changed from -0.0 to 0.0 (formatting only) before the full run. `__init__.py` was committed after the run too.
- Only uniform states were tested. Mixed states (some people on, some off) are not covered.
- The twin symmetry holds exactly because commit noise and people noise are the same for 0 and 1; asymmetric noise is not tested.
