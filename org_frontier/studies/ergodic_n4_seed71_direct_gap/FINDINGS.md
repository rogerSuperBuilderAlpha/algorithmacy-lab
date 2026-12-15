# ergodic_n4_seed71_direct_gap — findings

**Status: RUN.** Direct bootstrap intervals for seed 71's gap to the other seeds of the same set: G_A = seed 71's high-F4 F6 = 0 share minus the pooled share of the other seeds; G_B = pooled ρ(F4, F6) of the other seeds minus seed 71's ρ. Each unit rule (fixed, rebuilt) and each set that keeps seed 71.
Pre-registered in [`hypotheses.md`](hypotheses.md) (pushed as commit `85e04f3a`, before any analysis code existed). Reanalysis of the committed scores of #1535 only; no new scoring.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Answer: the direct gap excludes 0 in all 10 rows, on both outcomes. Focus row, rebuilt units with seed 89 left out: G_A = +0.0791 [+0.0187, +0.1439] and G_B = +0.1409 [+0.0523, +0.2254]. So the near-miss in #1535 (separate intervals touching at 0.3234 against 0.3235) goes away when the gap itself gets an interval. H8 is false: that row's G_A interval starts at +0.0187, not above +0.02.**

## Controls (all PASS, `results/analyze_output.txt`)

- Gate; 5/5 PyPhi spot recomputes; attractor counts and basin entropy recomputed from spec equal the CSV for all 7,787 triadic forms; count − cycles = fixed points; triadic counts 877 / 2,110 / 1,800 / 1,500 / 1,500; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137 (9,709 rows).
- Fixed seed units 671 / 1,840 / 1,566 / 1,173 / 1,142; seed 71 fixed A 0.3969, B −0.1436; rebuilt without seed 89: seed 71 unit 511, A 0.3815, B −0.1671.
- #1519 fixed units, all five seeds: G_A +0.0899 [+0.0382, +0.1455], G_B +0.1112 [+0.0382, +0.1849] (same bootstrap scheme).

## Direct gaps

Bootstrap: 2,000 resamples, fresh `default_rng(11)` per row; every seed unit of the set resampled within itself, in the set's seed order; percentile 95%.

| rule | set | seed 71 unit | seed 71 A | others A | G_A [95%] | seed 71 B | others B | G_B [95%] |
|---|---|---|---|---|---|---|---|---|
| fixed | all five | 671 | 0.3969 | 0.3070 | +0.0899 [+0.0382, +0.1455] GAP | −0.1436 | −0.0325 | +0.1112 [+0.0382, +0.1849] GAP |
| fixed | leave out 89 | 671 | 0.3969 | 0.3024 | +0.0945 [+0.0375, +0.1574] GAP | −0.1436 | −0.0262 | +0.1174 [+0.0387, +0.1982] GAP |
| fixed | leave out 107 | 671 | 0.3969 | 0.3065 | +0.0903 [+0.0335, +0.1461] GAP | −0.1436 | −0.0409 | +0.1027 [+0.0233, +0.1782] GAP |
| fixed | leave out 131 | 671 | 0.3969 | 0.3049 | +0.0920 [+0.0358, +0.1504] GAP | −0.1436 | −0.0220 | +0.1216 [+0.0407, +0.2023] GAP |
| fixed | leave out 137 | 671 | 0.3969 | 0.3134 | +0.0835 [+0.0273, +0.1447] GAP | −0.1436 | −0.0406 | +0.1030 [+0.0277, +0.1838] GAP |
| rebuilt | all five | 671 | 0.3969 | 0.3070 | +0.0899 [+0.0382, +0.1455] GAP | −0.1436 | −0.0325 | +0.1112 [+0.0382, +0.1849] GAP |
| rebuilt | leave out 89 | 511 | 0.3815 | 0.3024 | **+0.0791 [+0.0187, +0.1439] GAP** | −0.1671 | −0.0262 | **+0.1409 [+0.0523, +0.2254] GAP** |
| rebuilt | leave out 107 | 671 | 0.3969 | 0.3065 | +0.0903 [+0.0335, +0.1461] GAP | −0.1436 | −0.0409 | +0.1027 [+0.0233, +0.1782] GAP |
| rebuilt | leave out 131 | 671 | 0.3969 | 0.3049 | +0.0920 [+0.0358, +0.1504] GAP | −0.1436 | −0.0220 | +0.1216 [+0.0407, +0.2023] GAP |
| rebuilt | leave out 137 | 671 | 0.3969 | 0.3134 | +0.0835 [+0.0273, +0.1447] GAP | −0.1436 | −0.0406 | +0.1030 [+0.0277, +0.1838] GAP |

Rows with the same units give the same numbers: rebuilt rows equal the fixed rows except for "leave out 89".

## Hypothesis tally

**7 of 8 true.** True: H1 (rebuilt, leave out 89: G_A interval excludes 0), H2 (same for G_B), H3 (G_A GAP in every row), H4 (G_B GAP in every row), H5 (rebuilt, leave out 89: G_A +0.0791 ≥ +0.05), H6 (fixed, all five: +0.0899 [+0.0382, +0.1455]), H7 (rebuilt G_A within 0.03 of fixed G_A in every set; largest difference 0.0154).
**False: H8.** In the rebuilt row without seed 89, the lower end of the G_A interval is +0.0187, not above +0.02. The other nine rows start between +0.0273 and +0.0382.

## Reading

- A direct interval for the gap is the right comparison, and it excludes 0 everywhere, including the rebuilt set without seed 89 where #1535's separate intervals touched.
- That row has the smallest G_A (+0.0791) and the widest interval, because seed 71's unit is smaller there (511 forms). Its lower end, +0.0187, is still above 0 but below the +0.02 I predicted.
- On B the rebuilt set without seed 89 has the largest gap (+0.1409), because seed 71's ρ is more negative there (−0.1671).
- This outlier line now has: seed 71 is an outlier with three, four and five seeds (#1505, #1509, #1514, #1519); the result depends on seed 71 alone (#1527, #1532); the ordinary share is 0.3070 (#1522); and seed 71's gap is about +0.08 to +0.09 on A under every unit rule. Further resampling checks of the same five seeds are unlikely to add much. What is missing is what produces the pattern.
- Nothing here says what produces the seed-71 pattern.

## Deviations

None from the pre-registered procedure.

## Caveats

Five seeds, one four-node 3-input family. The bootstrap resamples within the units as built for each row; it does not rebuild units inside resamples. The intervals are for the gap, not a cause.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
