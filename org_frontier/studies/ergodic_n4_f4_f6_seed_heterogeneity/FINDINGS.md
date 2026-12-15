# ergodic_n4_f4_f6_seed_heterogeneity — findings

**Status: RUN.** Does ρ(F4, F6) really differ across seeds 71, 89 and 107 (−0.1436, −0.0457, −0.0112)? Pre-registered in [`hypotheses.md`](hypotheses.md)
(commit `120a2bad`, before any code). No new scoring: streams copied unchanged from #1469 (seeds 71, 89), #1471 (seed 107) and #1477 (seed 131, partial).

**Answer: yes, the three values differ by more than chance. The difference is driven by seed 71, and the mix of F4 levels does not explain it.**

## Units and controls (all PASS, `results/analyze_output.txt`)

- Seed units as in #1482 / #1485: common sets of the samples, split by seed, F4 levels with ≥ 30 forms: seed 71 671 forms, seed 89 1,840, seed 107 1,566 (4,077 in all).
- Gate; 4/4 PyPhi spot recomputes (first triadic row of seeds 71, 89, 107, 131); 5,780 triadic forms with attractor count and basin entropy recomputed from spec equal the CSV; count − cycles = fixed points.
- #1485 reproduced: seed units 671 / 1,840 / 1,566 and ρ(F4, F6) = −0.1436 / −0.0457 / −0.0112.

## Key numbers (estimate [95% bootstrap interval], 2,000 resamples, numpy seed 11, percentile 95%)

| seed | forms | ρ(F4, F6) [95%] | standardised to the pooled F4 mix | F4 levels | distance of its level mix from the pooled mix |
|---|---|---|---|---|---|
| 71 | 671 | −0.1436 [−0.2151, −0.0739] | −0.1422 | 8 of 12 | 0.1075 |
| 89 | 1,840 | −0.0457 [−0.0926, +0.0023] | −0.0439 | 12 of 12 | 0.0264 |
| 107 | 1,566 | −0.0112 [−0.0629, +0.0387] | −0.0107 | 12 of 12 | 0.0305 |
| 131 (descriptive, partial sample) | 612 of its 993 triadic forms | −0.0638 [−0.1386, +0.0161] (−0.0897 on all 993) | | | |

| test | result | call |
|---|---|---|
| (1) Cochran Q across seeds 71, 89, 107 | **7.8903 on df 2, p = 0.0193**, I² 0.747, weighted mean ρ −0.0487 | HETEROGENEOUS |
| (2) permutation of the seed label within F4 level (2,000 shuffles) | observed Q 7.8903, **p = 0.0155** | DIFFER |
| (3) F4-level mix: range of raw ρ 0.1325, of standardised ρ 0.1315; V_mix | **+0.0010 [−0.0079, +0.0096]** | MIX_CONTRIBUTES |
| seed 71 − seed 89 | −0.0979 [−0.1843, −0.0135] | excludes 0 |
| seed 71 − seed 107 | −0.1325 [−0.2186, −0.0456] | excludes 0 |
| seed 89 − seed 107 | −0.0346 [−0.1063, +0.0339] | includes 0 |

## Deviation from the pre-registration (disclosed)

The pre-registered mix statistic (test 3) used "level means of midranks ... in the Pearson formula". As written, the correlation of level means is not the
Spearman correlation and does not equal it when the mixes match; in the first run it also failed (NaN) because seed 71 lacks 4 of the 12 pooled F4 levels.
It was replaced, after seeing that failure, by a **weighted Spearman**: each form is weighted by (pooled share of its F4 level) / (the seed's share of that level),
computed over the seed's own levels with the pooled shares renormalised over them. It equals the plain Spearman when the mixes match. Tests 1 and 2 and all
controls are as pre-registered. The mix call rule (on V_mix) is unchanged. A first run of the literal version gave NaN and no usable number.

## Hypothesis tally (call rules in `hypotheses.md`)

True: H3 (mix not MIX_EXPLAINS), H4 (seed 71 most negative, interval excludes 0), H5 (seed 107 interval includes 0), H6 (seed 71 − seed 107 excludes 0).
False: H1 (heterogeneity: p 0.0193, so HETEROGENEOUS), H2 (permutation p 0.0155, so DIFFER), H7 (seed 71 − seed 89 excludes 0). **4 of 7 true; the prediction matched on 3 of 7.**
I had expected the seeds not to differ beyond noise; they do.

## Reading

- ρ(F4, F6) is not one common value: Cochran Q p 0.0193 and the within-level permutation p 0.0155 both say the seeds differ.
- Seed 71 is the outlier: it is more negative than seed 89 (−0.0979, interval excludes 0) and than seed 107 (−0.1325, excludes 0), while seeds 89 and 107 do not differ detectably (−0.0346, includes 0).
  Seed 71 is also the smallest unit (671 forms).
- The F4-level mix does not explain it: standardising each seed to the pooled level mix moves the values by at most 0.002, and V_mix is +0.0010 with an interval spanning 0.
- Seed 131 (612 common-set forms) sits at −0.0638 [−0.1386, +0.0161], between seed 89 and seed 71 and consistent with either; it is descriptive only.
- For #1485 this means the seed-to-seed change in the F4–fixed-point tie is a real difference between seeds, not only noise; but with three seeds the pattern is one seed (71) against two.

## Caveats

Three seeds (plus one partial), one four-node 3-input family. Seed 71's unit has only 8 F4 levels. Cochran Q uses the 1.06 Spearman variance factor, an approximation.
The mix test uses a correction disclosed above. Multiple pairwise comparisons are not adjusted.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
