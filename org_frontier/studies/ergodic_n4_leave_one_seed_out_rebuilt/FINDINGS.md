# ergodic_n4_leave_one_seed_out_rebuilt — findings

**Status: RUN.** Does the leave-one-seed-out result of #1527 hold when the units are rebuilt for each set of four seeds instead of held fixed? Outcome A is the high-F4 F6 = 0 share; outcome B is whole-range ρ(F4, F6).
Pre-registered in [`hypotheses.md`](hypotheses.md) (pushed as commit `7346eb29`, before any analysis code existed). Reanalysis of the committed scores of #1527 only; no new scoring.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Answer: yes for the calls. With rebuilt units, leaving out seed 71 again gives no outlier (A p = 0.4244, B p = 0.3541), and leaving out any of seeds 89, 107, 131 or 137 again leaves seed 71 an outlier on both outcomes (A p 0.0012–0.0067, B p 0.0026–0.0220). But the p values are not all within 0.05 of #1527's fixed-unit values: without seed 71 they move by +0.0897 (A) and +0.0535 (B), so H7 and H8 are false. Every call is the same as in #1527.**

## Controls (all PASS, `results/analyze_output.txt`)

- Gate; 5/5 PyPhi spot recomputes; attractor counts and basin entropy recomputed from spec equal the CSV for all 7,787 triadic forms; count − cycles = fixed points; triadic counts 877 / 2,110 / 1,800 / 1,500 / 1,500; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137 (9,709 rows).
- #1519 fixed seed units 671 / 1,840 / 1,566 / 1,173 / 1,142; the rebuilt unit rule on all five seeds gives the same units.
- Five-seed rebuilt null reproduces #1519: A p 0.0020, B p 0.0089; none skipped.
- Leaving out seed 137 gives the four-seed set of #1514 and reproduces its rebuilt p values: A 0.0027, B 0.0173.

## Rebuilt leave-one-seed-out (10,000 splits each, fresh `default_rng(11)` per set; none skipped)

| left out | set | rebuilt units | T_A | largest \|δ\| A | A p rebuilt | A p fixed (#1527) | T_B | largest \|δ\| B | B p rebuilt | B p fixed (#1527) |
|---|---|---|---|---|---|---|---|---|---|---|
| 71 | 89, 107, 131, 137 | 1,815 / 1,566 / 1,173 / 1,142 | 0.0298 | 137 | **0.4244** NO_OUTLIER | 0.3347 | 0.0521 | 131 | **0.3541** NO_OUTLIER | 0.3006 |
| 89 | 71, 107, 131, 137 | 511 / 1,566 / 1,173 / 1,142 | 0.0791 | 71 | 0.0067 OUTLIER | 0.0013 | 0.1409 | 71 | 0.0026 OUTLIER | 0.0069 |
| 107 | 71, 89, 131, 137 | 671 / 1,840 / 1,173 / 1,142 | 0.0903 | 71 | 0.0016 OUTLIER | 0.0009 | 0.1027 | 71 | 0.0220 OUTLIER | 0.0168 |
| 131 | 71, 89, 107, 137 | 671 / 1,840 / 1,566 / 1,142 | 0.0920 | 71 | 0.0012 OUTLIER | 0.0006 | 0.1216 | 71 | 0.0029 OUTLIER | 0.0028 |
| 137 | 71, 89, 107, 131 | 671 / 1,840 / 1,566 / 1,173 | 0.0835 | 71 | 0.0027 OUTLIER | 0.0029 | 0.1030 | 71 | 0.0173 OUTLIER | 0.0134 |

Differences rebuilt − fixed primary: A +0.0897, +0.0054, +0.0007, +0.0006, −0.0002; B +0.0535, −0.0043, +0.0052, +0.0001, +0.0039 (left out 71, 89, 107, 131, 137).

Values in the rebuilt set without seed 71: A shares 0.3111, 0.3082, 0.3153, 0.2813; B ρ −0.0447, −0.0112, −0.0736, +0.0015. Without seed 89, seed 71's rebuilt unit has 511 forms, A share 0.3815, B ρ −0.1671.

## Hypothesis tally

**6 of 8 true.** True: H1 (A without 71: 0.4244 ≥ 0.05), H2 (A without 89/107/131/137: all < 0.05), H3 (A: seed 71 largest |δ| in each set that keeps it), H4 (B without 71: 0.3541 ≥ 0.05), H5 (B without 89/107/131/137: all < 0.05), H6 (B: seed 71 largest |δ| in each set that keeps it).
**False: H7** (A: |rebuilt − fixed| = 0.0897 when seed 71 is left out, not < 0.05) and **H8** (B: 0.0535 when seed 71 is left out, not < 0.05). In both cases the two p values are far above 0.05, so the call is unchanged.

## Reading

- Rebuilding the units does not change which seed carries the outlier: seed 71 does, as in #1527.
- The units only change when seed 71 or seed 89 is left out, because they share the OLD sample. Without seed 71, seed 89's unit is rebuilt on its own sample (1,815 forms instead of 1,840) and its A share moves from 0.3166 to 0.3111. Without seed 89, seed 71's unit drops from 671 to 511 forms and its A share from 0.3969 to 0.3815; the outlier still holds (A p 0.0067).
- Leaving out 107, 131 or 137 leaves every unit unchanged, and the rebuilt p values stay close to #1527's.
- Nothing here says what produces the seed-71 pattern.

## Deviations

None from the pre-registered procedure.

## Caveats

Five seeds, one four-node 3-input family. Each leave-one-out set has four seeds. When seed 89 is left out, seed 71's rebuilt unit is small (511 forms).

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
