# ergodic_n4_seed71_no_fixed_points — findings

**Status: RUN.** The no-fixed-point (F6 = 0) forms in seed 71: is seed 71's ρ(F4, F6) gap explained by having more F6 = 0 forms at high F4, or by a different F4 profile?
Pre-registered in [`hypotheses.md`](hypotheses.md) (commit `4aff2c38`, before any code). No new scoring: streams copied unchanged from #1469 (seeds 71, 89) and #1471 (seed 107).

**Answer: by the within-level prevalence of F6 = 0 forms. Seed 71 does not have more F6 = 0 forms overall (+0.026, interval includes 0); it has fewer at low F4 and more at high F4. Giving seed 71 the others' within-level F6 = 0 shares closes the gap (explained share +1.03 [+0.64, +1.97]).**

## Units and controls (all PASS, `results/analyze_output.txt`)

- Seed units as in #1482–#1497: seed 71 671 forms, seed 89 1,840, seed 107 1,566; **others** = seeds 89 + 107 pooled, 3,406 forms.
- Gate; 3/3 PyPhi spot recomputes; 4,787 triadic forms with attractor count and basin entropy recomputed from spec equal the CSV; count − cycles = fixed points.
- #1494 / #1497 reproduced: 671 / 1,840 / 1,566 forms; ρ(F4, F6) −0.1436 / −0.0457 / −0.0112; others −0.0296; G +0.1141; F6 = 0 counts 214 and 997.
- Weighted Spearman with equal weights equals the plain Spearman. Level contributions sum to ρ (to 1e-12). Counterfactual fallbacks (missing level/group): 0.
- Bootstrap: 2,000 resamples within each seed unit, one numpy `default_rng(11)`, seeds in order 71, 89, 107, percentile 95%.

## Gap

| quantity | estimate [95%] |
|---|---|
| seed 71 ρ(F4, F6) | −0.1436 [−0.2135, −0.0682] |
| others ρ(F4, F6) | −0.0296 [−0.0615, +0.0063] |
| G = others − seed 71 | +0.1141 [+0.0311, +0.1915] |

## Share of F6 = 0 forms

Overall: seed 71 0.3189, others 0.2927; difference +0.0262 [−0.0123, +0.0645].

| F4 | n seed 71 | n others | share F6 = 0, seed 71 | share F6 = 0, others | difference [95%] |
|---|---|---|---|---|---|
| 5.25 | 58 | 249 | 0.1724 | 0.2289 | −0.0565 [−0.1635, +0.0565] |
| 5.50 | 84 | 337 | 0.1786 | 0.2789 | −0.1004 [−0.1967, +0.0036] |
| 5.75 | 89 | 456 | 0.2809 | 0.2873 | −0.0064 [−0.1048, +0.0988] |
| 6.00 | 120 | 469 | 0.3083 | 0.2687 | +0.0397 [−0.0519, +0.1332] |
| 6.25 | 104 | 441 | 0.3942 | 0.2948 | +0.0994 [−0.0025, +0.2115] |
| 6.50 | 84 | 410 | 0.3452 | 0.2902 | +0.0550 [−0.0519, +0.1634] |
| 6.75 | 72 | 364 | 0.3750 | 0.3022 | +0.0728 [−0.0465, +0.1975] |
| 7.00 | 60 | 246 | 0.5000 | 0.3496 | +0.1504 [+0.0008, +0.2858] |

The share of F6 = 0 forms rises with F4 in seed 71 (0.17 at F4 = 5.25 to 0.50 at F4 = 7.00) and is flatter in the others (0.23 to 0.35).

## F4 profile

| group | mean F4, seed 71 | mean F4, others | seed 71 − others [95%] |
|---|---|---|---|
| F6 = 0 forms | 6.2512 | 6.2412 | +0.0099 [−0.0709, +0.0876] |
| F6 > 0 forms | 6.0449 | 6.1622 | −0.1173 [−0.1715, −0.0656] |

The F6 = 0 forms have about the same mean F4 in both; the F6 > 0 forms sit at lower F4 in seed 71.

## Counterfactuals (seed 71 re-weighted toward the others; weighted Spearman with fixed ranks)

| counterfactual | seed 71 ρ re-weighted [95%] | explained share of G [95%] | call |
|---|---|---|---|
| C1 within-level prevalence of F6 = 0 | −0.0260 [−0.0774, +0.0265] | **+1.0312 [+0.6377, +1.9652]** | EXPLAINS |
| C2 F4 profile of the F6 = 0 forms | −0.0687 [−0.1282, −0.0097] | +0.6565 [+0.2217, +1.3908] | PARTIAL |
| C3 F4 profile of the F6 > 0 forms | −0.1055 [−0.1716, −0.0336] | +0.3343 [−0.0050, +0.9364] | PARTIAL |
| C4 all three | +0.0918 [−0.0066, +0.2136] | +2.0639 [+1.2720, +4.0540] | EXPLAINS |

C4 overshoots (explained share above 2): with all three applied, seed 71's re-weighted correlation is +0.0918, above the others' −0.0296. The three
counterfactuals are not additive, and the re-weighting changes the rank structure through ties only through the fixed ranks; treat C4 as "more than closes", not as a decomposition.

## Exact level decomposition (rank covariance)

| F4 | seed 71 L (F6 = 0 part, F6 > 0 part) | others L (F6 = 0 part, F6 > 0 part) | others − seed 71 |
|---|---|---|---|
| 5.25 | −0.0210 (+0.0299, −0.0509) | −0.0118 (+0.0321, −0.0438) | +0.0092 |
| 5.50 | −0.0317 (+0.0345, −0.0662) | +0.0044 (+0.0420, −0.0376) | +0.0361 |
| 5.75 | −0.0151 (+0.0364, −0.0514) | −0.0025 (+0.0381, −0.0406) | +0.0126 |
| 6.00 | −0.0013 (+0.0161, −0.0173) | −0.0017 (+0.0138, −0.0155) | −0.0005 |
| 6.25 | −0.0045 (−0.0270, +0.0225) | −0.0001 (−0.0091, +0.0089) | +0.0044 |
| 6.50 | −0.0065 (−0.0457, +0.0393) | −0.0031 (−0.0282, +0.0251) | +0.0033 |
| 6.75 | −0.0195 (−0.0631, +0.0436) | +0.0027 (−0.0428, +0.0456) | +0.0222 |
| 7.00 | −0.0441 (−0.0895, +0.0454) | −0.0061 (−0.0438, +0.0377) | +0.0380 |

Summed over levels, the F6 = 0 part of (others − seed 71) is +0.1105 (share of G +0.9689) and the F6 > 0 part +0.0149 (share +0.1306). The leading level by
|difference| is F4 = 7.00 (+0.0380), followed by F4 = 5.50 (+0.0361): the difference sits at both ends of the F4 range.

## Hypothesis tally (call rules in `hypotheses.md`)

True: H2, H3, H4, H5, H6, H7, H8. False: **H1** (overall share of F6 = 0 higher in seed 71 with lower bound > 0: difference +0.0262 [−0.0123, +0.0645]).
**7 of 8 true; the prediction (all eight true) matched on 7 of 8.**

## Reading

- Seed 71's gap is a matter of **where** its no-fixed-point forms sit, not how many there are overall: fewer at low F4, more at high F4, so the no-fixed-point
  forms pull the correlation down more strongly in seed 71.
- The prevalence counterfactual (C1) closes the gap; the profile of the F6 = 0 forms (C2) is PARTIAL, and its mean F4 is nearly the same in both (+0.0099).
  The F6 > 0 forms do sit at lower F4 in seed 71 (−0.1173, interval excludes 0), and C3 is PARTIAL.
- The exact decomposition agrees: the F6 = 0 part carries 97% of G.
- These are descriptions of the joint distribution, not causes. No deviation from the pre-registered procedure was made.

## Caveats

Three seeds, one four-node 3-input family. Seed 71 is the smallest unit (671 forms). Counterfactual shares can exceed 1 because re-weighting can move ρ past the others' value.
The counterfactuals re-weight seed 71 toward the others only.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
