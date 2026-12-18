# ergodic_n4_pooled_highf4_no71 — findings

**Status: RUN.** What is the ordinary high-F4 F6 = 0 share, pooled over seeds 89, 107, 131 and 137, with an interval, and how far does seed 71 depart from it?
Pre-registered in [`hypotheses.md`](hypotheses.md) (pushed as commit `33ea0cf0`, before any analysis code existed). Reanalysis of the committed scores of #1519 only; no new scoring.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Answer: the ordinary share is q_o = 0.3070 [0.2902, 0.3235] (897 of 2,922 high-F4 forms). Seed 71 is at 0.3969 [0.3471, 0.4520], a departure G = +0.0899 [+0.0382, +0.1455]. The four ordinary seeds are homogeneous (Cochran Q = 2.50, df 3, p = 0.4751), and seed 71's interval does not overlap the pooled interval.**

## Controls (all PASS, `results/analyze_output.txt`)

- Gate; 5/5 PyPhi spot recomputes; attractor counts and basin entropy recomputed from spec equal the CSV for all 7,787 triadic forms; count − cycles = fixed points; triadic counts 877 / 2,110 / 1,800 / 1,500 / 1,500; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137 (9,709 rows).
- #1519 reproduced: seed units 671 / 1,840 / 1,566 / 1,173 / 1,142; high-F4 sets 320 / 938 / 808 / 593 / 583; shares 0.3969 / 0.3166 / 0.3082 / 0.3153 / 0.2813.
- #1501 reproduced: Gap_hi (seed 71 against seeds 89 + 107) +0.0842, sets 320 and 1,746.

## Estimates

Bootstrap: 2,000 resamples within seed units, `default_rng(11)`, percentile 95%.

| set | high-F4 forms | F6 = 0 | share [95%] |
|---|---|---|---|
| seed 71 | 320 | 127 | 0.3969 [0.3471, 0.4520] |
| seed 89 | 938 | 297 | 0.3166 [0.2862, 0.3466] |
| seed 107 | 808 | 249 | 0.3082 [0.2785, 0.3383] |
| seed 131 | 593 | 187 | 0.3153 [0.2803, 0.3542] |
| seed 137 | 583 | 164 | 0.2813 [0.2452, 0.3180] |
| **pooled 89 + 107 + 131 + 137 (q_o)** | **2,922** | **897** | **0.3070 [0.2902, 0.3235]** |

- Unweighted mean of the four ordinary shares q_u = 0.3054 [0.2881, 0.3219]; |q_u − q_o| = 0.0016.
- Departure G = q_71 − q_o = +0.0899 [+0.0382, +0.1455]. It equals seed 71's δ in #1519 (+0.0899), where the rest was the same four seeds.
- Width of the q_o interval: 0.0333.
- Heterogeneity among seeds 89, 107, 131, 137: Cochran Q = 2.5009, df 3, p_Q = 0.4751 → HOMOGENEOUS.

## Hypothesis tally

**8 of 8 true:** H1 (q_o 0.3070 in [0.28, 0.33]), H2 (G +0.0899 > 0, interval excludes 0), H3 (G +0.0899 > +0.0842), H4 (homogeneous, p 0.4751), H5 (0.3969 > 0.3235 and intervals [0.3471, 0.4520] and [0.2902, 0.3235] do not overlap), H6 (|q_u − q_o| 0.0016 ≤ 0.01), H7 (all four ordinary shares below 0.3969), H8 (width 0.0333 < 0.05).

## Reading

- The ordinary high-F4 share is about 0.31, known to about ±0.017. Seed 71 is about 0.09 above it, roughly 29% higher in relative terms (0.3969 / 0.3070 − 1 = 0.29).
- The four seeds other than 71 agree with each other within sampling noise, so pooling them is reasonable. Seed 71 is the one seed outside that group.
- Pooling all four ordinary seeds gives a slightly larger departure than #1501's comparison with seeds 89 + 107 only (+0.0899 against +0.0842), mostly because seed 137 is lower (0.2813).
- Nothing here says what produces the seed-71 pattern.

## Deviations

None from the pre-registered procedure. Two setup slips in the analysis script, both fixed before any output existed: constants dropped while trimming the scoring code (a NameError on the first run).

## Caveats

Five seeds, one four-node 3-input family. Seed 71's high-F4 set has 320 forms. The estimate describes the share, not a cause.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
