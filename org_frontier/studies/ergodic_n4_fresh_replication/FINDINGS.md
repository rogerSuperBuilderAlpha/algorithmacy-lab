# ergodic_n4_fresh_replication — findings

**Status: RUN.** Out-of-sample replication of seven headline findings from Rounds 7–13 (#1461–#1470) on a fresh stream of
four-node random forms drawn with seed 107 (pre-registered in [`hypotheses.md`](hypotheses.md), commit `a05c8bbc`, before code).

## Sample

- Same generator, family and pipeline as the seed-71/89 streams: four 3-input truth tables, each `randrange(256)`; Φ from
  `classify_rules`; attractors from `find_attractors(next_map(rules, 4))`; triadic means Φ > 1e-6.
- Seed 107, target 1,800 triadic. The run scored **1,953 forms (1,800 triadic, 153 dyadic)** in 1,402.8 s at 2 jobs; 0 draws
  skipped; no overlap with seeds 23/37/53/71/89; no duplicates; 45-minute guard not hit (`results/compute_output.txt`).
- Timing batch before the run (seed 424242, timing only, not used): 80 forms in 53.5 s, 71 triadic.

## Controls (all PASS, `results/analyze_output.txt`)

Gate; 3/3 spot recomputes; `Random(89)` reproduces the first 5 seed-89 specs; attractor count and basin entropy recomputed
from spec equal the CSV for all 1,800 fresh triadic forms, and count − cycles = fixed points for all. The same code on the old
2,987 forms reproduces every original number: (a) +0.1556, (b) +0.0282, (c) +0.1486 / +0.0913, (d) 0.2197, (e) common 2,629,
none +0.0406, F4-alone +0.0877, (f) F9-alone +0.0037, (g) pooled +0.0380, unstratified +0.1106.

## Replication table

| Test | Original (2,987 forms) | Fresh seed 107 (1,800 forms) | 95% interval | Call |
|---|---|---|---|---|
| (a) ρ(Φ, cycles) | +0.1556 | +0.1533 | [+0.1061, +0.1978] | REPLICATES |
| (b) ρ(Φ, fixed points) | +0.0282 | +0.0509 | [+0.0042, +0.0972] | UNRESOLVED |
| (c) raw ρ(Φ, K) − partial ρ(Φ, K \| cycles) | +0.1486 → +0.0913 (+0.0573) | +0.1636 → +0.1075 (+0.0560) | [+0.0339, +0.0771] | REPLICATES |
| (d) \|ρ(F4, cycles)\| − ρ(Φ, cycles) | 0.2197 vs 0.1556 (+0.0641) | 0.1996 vs 0.1533 (+0.0463) | [+0.0018, +0.0924] | REPLICATES |
| (e) fixed points: F4-alone − none | +0.0471 | +0.0021 (none +0.0701, F4-alone +0.0722; 1,566 forms) | [−0.0340, +0.0405] | UNRESOLVED |
| (f) fixed points: F9-alone − none | −0.0368 | −0.0073 | [−0.0344, +0.0184] | REPLICATES |
| (g) pooled within-F4 ρ(Φ, cycles), levels ≥ 100 | +0.0380 (ratio 0.344) | +0.0599 (ratio 0.556; 8 levels, 1,421 forms) | [+0.0032, +0.1153] | FAILS |

Bootstrap: 2,000 resamples, numpy seed 11, percentile 95%; (a)–(d) simple over the 1,800 forms; (e)–(f) simple over the common
set of (F4, F9) cells with ≥ 30 forms (25 cells), with F4 levels (12) or F9 levels (3) with ≥ 30 forms; (g) stratified within
F4 levels with ≥ 100 forms. Call rules are those fixed in `hypotheses.md`.

## Reading

- **Held up:** Φ's link to the number of cycles (a) is almost exactly the same size on new forms (+0.153 vs +0.156). Part of
  Φ's link to attractor count runs through cycles (c), by about the same amount. Net sensitivity (F4) still tracks cycles more
  strongly than Φ does (d), though the gap is smaller (+0.046, lower bound just above 0). F9 does not uncover a hidden Φ–fixed
  point link (f).
- **Not settled:** Φ's link to fixed points (b) is +0.051 here; the interval excludes 0 and its point sits just above the 0.05
  "near zero" bound, so neither REPLICATES nor FAILS. The F4 masking effect (e) did not show up: on fresh forms Φ's link to
  fixed points is already +0.070 with no strata, and holding F4 fixed adds only +0.002.
- **Did not hold:** #1466's "Φ's cycles link is absorbed by F4" (g). On fresh forms the pooled within-F4 link is +0.060 with a
  lower bound above 0, and it keeps 56% of the unstratified value, above the 0.5 failure bar. Some of Φ's cycles link
  survives holding net sensitivity fixed.
- 4 of 7 hypotheses true (H1, H3, H4, H6). Predictions that missed: (b) predicted +0.02 (got +0.051), (e) predicted +0.03 and
  UNRESOLVED (got +0.002, UNRESOLVED as predicted), (g) predicted REPLICATES (got FAILS).

## Caveats

One fresh seed; four-node, 3-input family only. The (b) call turns on a pre-registered bound (0.05) that the point barely
crosses. PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
