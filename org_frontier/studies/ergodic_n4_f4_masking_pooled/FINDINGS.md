# ergodic_n4_f4_masking_pooled — findings

**Status: RUN.** Do #1469's F4 masking (+0.0471) and #1471's (+0.0021) differ by more than chance, and what does the pooled sample say?
Pre-registered in [`hypotheses.md`](hypotheses.md) (commit `7806ee7d`, before any code). No new scoring: the three streams are
copied unchanged from #1469 (seeds 71, 89) and #1471 (seed 107).

**Answer: the pooled masking is real but small (+0.0393 [+0.0162, +0.0627] with a sample term). Whether the two samples differ is a borderline call: the bootstrap interval for the difference just includes 0 (−0.0015) while the permutation check gives p = 0.0375.**

## Controls (all PASS, `results/analyze_output.txt`)

Gate; 3/3 PyPhi spot recomputes; attractor count and basin entropy recomputed from spec equal the CSV for all 4,787 triadic forms; count − cycles
= fixed points. **#1469:** common set 2,629 forms, 13 F4 levels, none +0.0406, F4-alone +0.0877, Δ +0.0471, and the interval [+0.0209, +0.0745]
reproduces. **#1471:** 1,566 forms, 12 levels, none +0.0701, F4-alone +0.0722, Δ +0.0021, interval [−0.0340, +0.0405] reproduces (gating).
Pooled sample: 4,195 common-set forms. Bootstrap: 2,000 resamples, numpy seed 11, percentile 95%; OLD and FRESH resampled independently.

## Key numbers

| quantity | estimate [95% interval] | call |
|---|---|---|
| Δ_OLD (F4-alone − none; none +0.0406, F4-alone +0.0877) | +0.0471 [+0.0209, +0.0745] | |
| Δ_FRESH (none +0.0701, F4-alone +0.0722) | +0.0021 [−0.0340, +0.0405] | |
| **D = Δ_OLD − Δ_FRESH** | **+0.0450 [−0.0015, +0.0907]** | NOT_DISTINGUISHABLE |
| permutation of the sample label within F4 level (2,000) | observed D +0.0450, **p = 0.0375** | below 0.05 |
| none_FRESH − none_OLD | +0.0295 [−0.0332, +0.0900] | includes 0 |
| F4-alone_FRESH − F4-alone_OLD | −0.0156 [−0.0873, +0.0561] | includes 0 |
| **Δ_pooled, sample term** (within-sample none +0.0457; within-(sample, F4 level) +0.0850; 4,195 forms) | **+0.0393 [+0.0162, +0.0627]** | MASKING |
| Δ_seed-term (4,077 forms; within-seed none +0.0597; within-(seed, F4 level) +0.0901) | +0.0304 [+0.0062, +0.0543] | MASKING |
| Δ per seed, descriptive: 71 / 89 / 107 | +0.0646 [+0.0168, +0.1152] / +0.0470 [+0.0145, +0.0796] / +0.0021 [−0.0346, +0.0379] | |
| ρ(F4, Φ): OLD / FRESH / OLD − FRESH | +0.4615 [+0.4300, +0.4918] / +0.4486 [+0.4055, +0.4907] / +0.0129 [−0.0365, +0.0647] | includes 0 |
| ρ(F4, F6): OLD / FRESH / OLD − FRESH | −0.0558 [−0.0942, −0.0177] / −0.0112 [−0.0629, +0.0387] / −0.0447 [−0.1096, +0.0199] | includes 0 |

## Hypothesis tally (call rules in `hypotheses.md`)

True: H1 (Δ_pooled MASKING), H2 (D NOT_DISTINGUISHABLE), H4, H5, H6, H7, H8 (Δ_seed-term MASKING). False: **H3** (permutation p 0.0375, predicted ≥ 0.05).
**7 of 8 true; the prediction (all eight true) matched on 7 of 8.**

## Reading

- Holding F4 fixed raises Φ's link to fixed points on the pooled forms by about +0.04 (+0.0393 with a sample term, +0.0304 with a seed term,
  both with lower bounds above 0). So the masking in #1469 is not a pure accident of its sample, and it is smaller than that sample alone suggested.
- Seed 107 is the odd one out: Δ is +0.065 for seed 71, +0.047 for seed 89 and +0.002 for seed 107. The pre-registered difference D = +0.0450
  has a bootstrap interval that includes 0 by 0.0015 and a permutation p of 0.0375. The two checks straddle the line, so this is a borderline
  case, not a clear difference and not a clear match. The pre-registered call is NOT_DISTINGUISHABLE.
- Where a difference could come from: F4 tracks Φ equally in both samples (+0.46 vs +0.45), and tracks fixed points more in OLD (−0.056) than FRESH
  (−0.011). That is consistent with the masking being smaller in FRESH, but the difference in ρ(F4, F6) (−0.0447) has an interval that includes 0, so it
  is a description, not a finding.

## Caveats

Two samples, one four-node 3-input family. The bootstrap and permutation checks use different null ideas (the permutation null shares the F4 mix
of the two samples and asks whether the label matters) and gave different sides of 0.05, which is why the call is borderline. The seed-term variant
drops forms in (seed, F4 level) groups under 30 (4,077 of 4,195 forms kept). No joint model of seed and F4 interactions was fitted.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
