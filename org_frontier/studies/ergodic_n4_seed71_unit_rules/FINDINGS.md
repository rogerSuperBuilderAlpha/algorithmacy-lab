# ergodic_n4_seed71_unit_rules — findings

**Status: RUN.** How do seed 71's A share (high-F4 F6 = 0 share) and B correlation (ρ(F4, F6)), with intervals, compare under each unit rule: fixed units, and rebuilt units for all five seeds and for each leave-one-out set that keeps seed 71?
Pre-registered in [`hypotheses.md`](hypotheses.md) (pushed as commit `fa33802f`, before any analysis code existed). Reanalysis of the committed scores of #1532 only; no new scoring.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Answer: seed 71's values barely move across unit rules. In 9 of the 10 rows seed 71's unit is the same 671 forms, with A 0.3969 [0.3429, 0.4508] and B −0.1436 [−0.2151, −0.0739]. Only the rebuilt rule without seed 89 changes it: 511 forms, A 0.3815 [0.3234, 0.4427], B −0.1671 [−0.2575, −0.0838]. In every row A is above 0.35 and B is below −0.10 with an interval that excludes 0. H4 is false: in that one row the lower end of seed 71's A interval (0.3234) is not above the upper end of #1522's ordinary interval (0.3235), missing by 0.0001.**

## Controls (all PASS, `results/analyze_output.txt`)

- Gate; 5/5 PyPhi spot recomputes; attractor counts and basin entropy recomputed from spec equal the CSV for all 7,787 triadic forms; count − cycles = fixed points; triadic counts 877 / 2,110 / 1,800 / 1,500 / 1,500; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137 (9,709 rows).
- #1519 fixed seed units 671 / 1,840 / 1,566 / 1,173 / 1,142.
- #1519 fixed seed 71, using #1519's bootstrap scheme (all five units resampled in order): A 0.3969 [0.3471, 0.4520], B −0.1436 [−0.2140, −0.0754].
- #1532 rebuilt without seed 89: seed 71 unit 511, A 0.3815, B −0.1671.

## Seed 71 under each unit rule

Intervals: this study's pre-registered scheme, 2,000 resamples of seed 71's unit alone, fresh `default_rng(11)` per row, percentile 95%. These intervals differ slightly from #1519's published ones because #1519 resampled all five units from one generator.

| rule | set | unit forms | high-F4 forms | A share [95%] | A interval vs #1522 ordinary [0.2902, 0.3235] | B ρ [95%] |
|---|---|---|---|---|---|---|
| fixed | all five | 671 | 320 | 0.3969 [0.3429, 0.4508] | ABOVE | −0.1436 [−0.2151, −0.0739] |
| fixed | leave out 89 | 671 | 320 | 0.3969 [0.3429, 0.4508] | ABOVE | −0.1436 [−0.2151, −0.0739] |
| fixed | leave out 107 | 671 | 320 | 0.3969 [0.3429, 0.4508] | ABOVE | −0.1436 [−0.2151, −0.0739] |
| fixed | leave out 131 | 671 | 320 | 0.3969 [0.3429, 0.4508] | ABOVE | −0.1436 [−0.2151, −0.0739] |
| fixed | leave out 137 | 671 | 320 | 0.3969 [0.3429, 0.4508] | ABOVE | −0.1436 [−0.2151, −0.0739] |
| rebuilt | all five | 671 | 320 | 0.3969 [0.3429, 0.4508] | ABOVE | −0.1436 [−0.2151, −0.0739] |
| rebuilt | leave out 89 | 511 | 270 | 0.3815 [0.3234, 0.4427] | NOT_ABOVE | −0.1671 [−0.2575, −0.0838] |
| rebuilt | leave out 107 | 671 | 320 | 0.3969 [0.3429, 0.4508] | ABOVE | −0.1436 [−0.2151, −0.0739] |
| rebuilt | leave out 131 | 671 | 320 | 0.3969 [0.3429, 0.4508] | ABOVE | −0.1436 [−0.2151, −0.0739] |
| rebuilt | leave out 137 | 671 | 320 | 0.3969 [0.3429, 0.4508] | ABOVE | −0.1436 [−0.2151, −0.0739] |

Rebuilt without seed 89: seed 71's unit (511) is a subset of the fixed unit (671). Differences rebuilt − fixed: A −0.0154 [−0.0713, +0.0097]; B −0.0235 [−0.0548, +0.0910] (reported only; bootstrap of 2,000 resamples of seed 71's triadic forms, both units rebuilt inside each resample, none skipped). Both intervals include 0.

## Hypothesis tally

**7 of 8 true.** True: H1 (same unit in the other nine rows), H2 (511 forms, subset of the fixed unit), H3 (A > 0.35 in every row; lowest 0.3815), H5 (B < −0.10 in every row; highest −0.1436), H6 (B interval excludes 0 in every row), H7 (|A difference| 0.0154 ≤ 0.03), H8 (|B difference| 0.0235 ≤ 0.03).
**False: H4.** In the rebuilt row without seed 89, seed 71's A interval starts at 0.3234, which is not above 0.3235. The other nine rows are ABOVE.

## Reading

- Seed 71's A share and B correlation do not depend on the unit rule except when seed 89, its OLD partner, is left out and seed 71's common set is built on seed 71 alone.
- Even there the point values stay close (A 0.3815 against 0.3969; B −0.1671 against −0.1436), and the differences' intervals include 0. What changes is the interval width: with 270 instead of 320 high-F4 forms, the A interval reaches down to 0.3234.
- So under the rebuilt rule without seed 89, seed 71's A share is still above the ordinary value in point terms, but its interval just touches the ordinary interval. #1532 still found seed 71 an outlier in that set (A p 0.0067), because that test uses the deviation from the rest, not this interval comparison.
- Nothing here says what produces the seed-71 pattern.

## Deviations

None from the pre-registered procedure. One control implementation fix before the study finished: the #1519 interval control first used this study's bootstrap scheme (seed 71 resampled alone) and so did not match #1519's published intervals; it was changed to #1519's scheme, which resamples all five units in order. The row intervals follow the pre-registered scheme and were not changed.

## Caveats

Five seeds, one four-node 3-input family. The comparison with #1522's ordinary interval compares two separately computed intervals; it is not a test of the difference.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
