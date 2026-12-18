# ergodic_n4_leave_one_seed_out — findings

**Status: RUN.** How much does each seed contribute to #1519's five-seed outlier result? Leave each seed out in turn and redo the max-deviation calibration on the other four, for outcome A (high-F4 F6 = 0 share) and outcome B (whole-range ρ(F4, F6)).
Pre-registered in [`hypotheses.md`](hypotheses.md) (pushed as commit `0eb27d4b`, before any analysis code existed). Reanalysis of the committed scores of #1519/#1522 only; no new scoring.
No node feature, function class, loop-sign or basin statistic is used, and the sia early stop is not studied.

**Answer: the result depends on seed 71 alone. Without seed 71, the other four seeds show no outlier: A p = 0.3347, B p = 0.3006 (fixed primary). Without any one of seeds 89, 107, 131 or 137, seed 71 stays an outlier on both outcomes (A p 0.0006–0.0029, B p 0.0028–0.0168, fixed primary) and has the largest deviation in every such set.**

## Controls (all PASS, `results/analyze_output.txt`)

- Gate; 5/5 PyPhi spot recomputes; attractor counts and basin entropy recomputed from spec equal the CSV for all 7,787 triadic forms; count − cycles = fixed points; triadic counts 877 / 2,110 / 1,800 / 1,500 / 1,500; no duplicate specs across seeds 23, 37, 53, 71, 89, 107, 131, 137 (9,709 rows).
- #1519 reproduced: seed units 671 / 1,840 / 1,566 / 1,173 / 1,142; A shares 0.3969 / 0.3166 / 0.3082 / 0.3153 / 0.2813; B ρ −0.1436 / −0.0457 / −0.0112 / −0.0736 / +0.0015; five-seed p: A 0.0013 / 0.0011, B 0.0090 / 0.0068 (primary / stratified).
- #1522 reproduced: pooled A share without seed 71 = 0.3070.
- Leaving out seed 137 gives the four-seed set of #1514 and reproduces it: A p 0.0029 / 0.0025, B p 0.0134 / 0.0153.

## Leave-one-seed-out (fixed units held as in #1519; 10,000 splits each, fresh `default_rng(11)` per set)

| left out | set | T_A | largest \|δ\| A | A p primary | A p stratified | T_B | largest \|δ\| B | B p primary | B p stratified |
|---|---|---|---|---|---|---|---|---|---|
| 71 | 89, 107, 131, 137 | 0.0321 | 137 | **0.3347** NO_OUTLIER | **0.3331** NO_OUTLIER | 0.0516 | 131 | **0.3006** NO_OUTLIER | **0.3089** NO_OUTLIER |
| 89 | 71, 107, 131, 137 | 0.0945 | 71 | 0.0013 OUTLIER | 0.0007 OUTLIER | 0.1174 | 71 | 0.0069 OUTLIER | 0.0039 OUTLIER |
| 107 | 71, 89, 131, 137 | 0.0903 | 71 | 0.0009 OUTLIER | 0.0018 OUTLIER | 0.1027 | 71 | 0.0168 OUTLIER | 0.0154 OUTLIER |
| 131 | 71, 89, 107, 137 | 0.0920 | 71 | 0.0006 OUTLIER | 0.0009 OUTLIER | 0.1216 | 71 | 0.0028 OUTLIER | 0.0026 OUTLIER |
| 137 | 71, 89, 107, 131 | 0.0835 | 71 | 0.0029 OUTLIER | 0.0025 OUTLIER | 0.1030 | 71 | 0.0134 OUTLIER | 0.0153 OUTLIER |

Five seeds (#1519): A p 0.0013 / 0.0011; B p 0.0090 / 0.0068.

Values in the set without seed 71: A shares 0.3166, 0.3082, 0.3153, 0.2813; B ρ −0.0457, −0.0112, −0.0736, +0.0015.

## Hypothesis tally

**8 of 8 true:** H1 (A without 71: p 0.3347 ≥ 0.05), H2 (A without 89/107/131/137: all p < 0.05), H3 (A: seed 71 largest |δ| in each set that keeps it), H4 (B without 71: p 0.3006 ≥ 0.05), H5 (B without 89/107/131/137: all p < 0.05), H6 (B: seed 71 largest |δ| in each set that keeps it), H7 (A without 71, stratified: 0.3331 ≥ 0.05), H8 (A stratified without each other seed: all < 0.05).

## Reading

- Seed 71 is the whole of the outlier signal. Remove it and the remaining four seeds look like one group on both outcomes (p about 0.30–0.33).
- No other seed is needed for the result: every set of four that keeps seed 71 is OUTLIER on both outcomes, with p between 0.0006 and 0.0029 for A and between 0.0028 and 0.0168 for B.
- On outcome B the p varies more across the sets (0.0028 to 0.0168) than on A, because seed 131's ρ lies between seed 71 and the others; leaving seed 131 out gives the smallest B p (0.0028).
- Nothing here says what produces the seed-71 pattern.

## Deviations

None from the pre-registered procedure. One code fix before any leave-one-out result existed: the five-seed control compared the p values against a tuple that also held split counts, so it reported FAIL although the printed p values matched #1519; the comparison was corrected to use the p values only.

## Caveats

Five seeds, one four-node 3-input family. Each leave-one-out set has four seeds, and the units are those of #1519, held fixed. The rebuilt-unit null was not run.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
