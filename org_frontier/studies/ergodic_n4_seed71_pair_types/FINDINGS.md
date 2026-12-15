# ergodic_n4_seed71_pair_types — findings

**Status: RUN.** Do F9, the mutual-pair-type counts or signed edge counts explain seed 71's higher share of no-fixed-point (F6 = 0) forms at high F4?
Pre-registered in [`hypotheses.md`](hypotheses.md) (commit `fe40c202`, before any code). No new scoring: streams copied unchanged from #1469 (seeds 71, 89) and #1471 (seed 107).
No node sensitivity is used (a parallel round tests those on another link).

**Answer: no. None of F9, PP, MM, SAME, EPOS, ENEG, EZERO or the joint (F9, SAME) explains the gap; the largest forward explained share is F9's +0.1833 [+0.0284, +0.6437] (NO). Holding F9 fixed, seed 71's F6 = 0 share at high F4 is still higher by +0.0696 [+0.0099, +0.1275].**

## Units and controls (all PASS, `results/analyze_output.txt`)

- Seed units as in #1482–#1499: seed 71 671, seed 89 1,840, seed 107 1,566 forms; **others** = seeds 89 + 107 pooled, 3,406 forms.
- **Target set** = forms with F4 ≥ 6.25 in the unit: seed 71 320 forms, others 1,746 forms.
- Gate; 3/3 PyPhi spot recomputes; 4,787 triadic forms recomputed from spec; count − cycles = fixed points; the pair-feature F9 equals the F9 of #1461–#1499 and the signed edge counts sum to 12.
- #1494 / #1497 / #1499 reproduced: 671 / 1,840 / 1,566 forms; ρ(F4, F6) −0.1436 / −0.0457 / −0.0112; F6 = 0 counts 214 and 997.
- Bootstrap: 2,000 resamples within each seed unit, one numpy `default_rng(11)`, seeds in order 71, 89, 107, percentile 95%.

## Gap at high F4

Share of F6 = 0 forms on the target set: seed 71 0.3969, others 0.3127; **Gap_hi = +0.0842 [+0.0252, +0.1431]**.

## Feature means on the target set (seed 71 − others)

| feature | seed 71 | others | difference [95%] |
|---|---|---|---|
| F9 (mixed mutual pairs) | 0.4469 | 0.3213 | +0.1256 [+0.0617, +0.1946] |
| PP (both +) | 0.2125 | 0.1976 | +0.0149 [−0.0358, +0.0679] |
| MM (both −) | 0.2437 | 0.2108 | +0.0330 [−0.0221, +0.0898] |
| SAME (PP + MM) | 0.4562 | 0.4084 | +0.0479 [−0.0266, +0.1183] |
| EPOS (+ edges) | 2.4562 | 2.2938 | +0.1624 [+0.0073, +0.3206] |
| ENEG (− edges) | 2.5750 | 2.3150 | +0.2600 [+0.0893, +0.4266] |
| EZERO (context-dependent edges) | 6.5750 | 6.9834 | −0.4084 [−0.5764, −0.2321] |

Seed 71's high-F4 forms have more mixed mutual pairs, more + and − edges and fewer context-dependent edges than the others.

Share of F6 = 0 by feature value (seed 71 vs others, values with ≥ 20 forms in both):
- F9 = 0: 0.340 (n 191) vs 0.287 (n 1,210); F9 = 1: 0.470 (n 115) vs 0.364 (n 511).
- SAME = 0: 0.453 (n 190) vs 0.343 (n 1,135); SAME = 1: 0.322 (n 115) vs 0.279 (n 516).
- ENEG = 0: 0.286 (n 21) vs 0.311 (n 122); ENEG = 1: 0.471 (n 51) vs 0.335 (n 370); ENEG = 2: 0.481 (n 81) vs 0.327 (n 520); ENEG = 3: 0.278 (n 90) vs 0.295 (n 413); ENEG = 4: 0.442 (n 52) vs 0.326 (n 227).

## Re-weighting counterfactuals (explained share of Gap_hi)

| feature | forward (seed 71 → others' feature mix) [95%] | call | reverse (others → seed 71's feature mix) [95%] | call |
|---|---|---|---|---|
| F9 | +0.1833 [+0.0284, +0.6437] | NO | +0.1428 [+0.0411, +0.4640] | NO |
| PP | −0.0586 [−0.3000, +0.0522] | NO | −0.0039 [−0.0858, +0.0618] | NO |
| MM | −0.0493 [−0.2494, +0.0483] | NO | −0.0298 [−0.1730, +0.0321] | NO |
| SAME | −0.0813 [−0.4053, +0.0380] | NO | −0.0293 [−0.1938, +0.0606] | NO |
| EPOS | +0.0802 [−0.1139, +0.4169] | NO | −0.0019 [−0.1187, +0.1025] | NO |
| ENEG | −0.1580 [−0.7112, +0.0452] | NO | −0.0980 [−0.4289, −0.0015] | NO |
| EZERO | +0.0847 [−0.3257, +0.4324] | NO | −0.1255 [−0.5152, −0.0087] | NO |
| JOINT (F9, SAME) | +0.1078 [−0.2206, +0.5356] | NO | +0.1070 [−0.0790, +0.4528] | NO |

Feature values present in one target set but not the other (weight set to 0), observed plus bootstrap: 8,286 occurrences.
On the observed target sets only 3 such value–direction cases exist, all rare values held only by the others (PP = 3, n 1; ENEG = 7, n 2; EZERO = 12, n 2);
the rest come from bootstrap resamples in which a rare value drops out of one set. They are counted, not corrected.

**Held-fixed check** on F9 (largest forward explained share): pooled F6 = 0 share difference seed 71 − others within F9 values = **+0.0696 [+0.0099, +0.1275]**.

## Hypothesis tally (call rules in `hypotheses.md`)

True: H1 (Gap_hi +0.0842, lower bound +0.0252), H2 (no single feature EXPLAINS), H3 (joint not EXPLAINS), H4 (F9 forward share > 0), H7 (mean F9 difference excludes 0), H8 (held-fixed difference lower bound > 0).
False: **H5** (ENEG forward explained share is −0.1580, not positive), **H6** (forward and reverse shares differ in sign for EPOS and EZERO). **6 of 8 true.**

## Reading

- Seed 71's high-F4 forms do differ structurally: more mixed mutual pairs (F9 +0.1256) and more signed edges. But re-weighting seed 71 to the others' mix of any of these features removes at most about a fifth of the gap (F9, +0.18), and the reverse re-weighting agrees for F9 (+0.14).
- Within F9 = 0 and within F9 = 1, seed 71 still has a higher F6 = 0 share (0.340 vs 0.287; 0.470 vs 0.364), so the gap is not a composition effect of F9.
- So the pair types and signed edge counts do not explain seed 71's pattern; whatever does is not among them. No deviation from the pre-registered procedure was made.

## Caveats

Three seeds, one four-node 3-input family. The target set of seed 71 has 320 forms. Explained shares have wide intervals. Features are coarse counts (F9 takes values 0 and 1 mostly).

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
