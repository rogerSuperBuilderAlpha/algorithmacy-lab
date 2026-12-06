# Findings: is the whole hub above its own parts?

Pinned PyPhi b78d0e342d37175cbd55cf35a6d52ae035b4c50f (`results.json`: 1.2.1.dev1470+gb78d0e342). Pre-registration commit 935e74704f9dbe63584a8bd61ab82abf26bc27c6. All numbers from `results/results.json`. Fresh grid: 42 cells, commit noise p in {0.03, 0.09, 0.16, 0.22, 0.28, 0.34, 0.42} x people noise q in {0.04, 0.10, 0.14, 0.22, 0.30, 0.40}, all-on state, for the 4-node network (hub + 3 people) and the 5-node network (hub + 4 people); every subsystem of at least two nodes was computed (11 and 26 per cell).

| | Bar (pre-registered) | Result |
|---|---|---|
| C1 every people-only subsystem has phi 0 | 4 per cell (4-node net) + 11 per cell (5-node net) = 630/630, 1e-9 | 630/630, all exactly 0 |
| C2 whole-hub closed form matches PyPhi, m = 3 and 4 | 42/42 each, 1e-6 | 42/42 each; largest difference 1.1e-15 (m = 3), 3.1e-15 (m = 4) |
| H1 every hub-containing subsystem has its class's law phi | 294/294 (4-node net), 630/630 (5-node net), 1e-9 | 294/294 and 630/630; largest difference 1.1e-15 and 3.1e-15 |
| H2 four-party hub above its best triad in exactly the 37 predicted cells | 42/42 signs | 42/42 (37 above, 5 below) |
| H3 five-party hub above its best tetrad in exactly the 34 predicted cells | 42/42 signs | 42/42 (34 above, 8 below) |
| H4 main-complex class equals the predicted class | 84/84 | 84/84 |

## The pattern (post-hoc description of the observed numbers)
- Four-party hub: the whole is below its best triad only at q = 0.40, p in {0.03, 0.09, 0.16, 0.22, 0.28}. Example (p = 0.09, q = 0.40): pairs 0.1379, triads 0.1723, whole 0.1551.
- Five-party hub: whole below its best part in 8 cells: q = 0.30 with p in {0.03, 0.09, 0.16} (the best part is a tetrad), q = 0.40 with p in {0.03, 0.09, 0.16, 0.22} (a triad) and p = 0.28 (a tetrad). Example (p = 0.09, q = 0.10, in the first quick cell): whole 1.082017 against best tetrad 1.023927, so above.
- At every q <= 0.22 the whole is the main complex in both networks; the departures all sit at q >= 0.30.

## Disclosure
- The hypotheses file says "all 5" people-only subsystems for the four-party network; the correct count is 4 (3 pairs and the triple) and the 630 in C1 is 42 x (4 + 11). The bar itself was written as "all people-only subsystems" and was met.
- A 2-cell `--quick` run (same code as the full run) was made after the pre-registration commit and before the full grid; both cells matched.
- `run.py` was committed after the run; it was not part of the pre-registered files.
- The smallest predicted margin between the top two classes is 0.004, so no tie rule is exercised.
- Only the classes already tested on fresh cells (the in-context law for r = 1, 2, 3 with b = 1, 2, 3) were used; nothing new was fitted.
