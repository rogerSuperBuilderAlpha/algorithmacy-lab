# ergodic_n4_attractor_lengths — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1515. Hypotheses, feature definitions and predicted drops:
[`hypotheses.md`](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`; no timing printed).
Statistic, design and bootstrap as #1515 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds). All intervals are 95%.

## Controls (all PASS)

Gate; CSV counts; attractor count and basin entropy recomputed from spec equal the CSV; fixed points = K − cycles; P2 + L3 = C1; Σ node sensitivities = 8·F4; F13 = F9 + F11 + F12; attractor count from the length list equals K,
L3 from the length list equals L3, and n_3 + n_4 + n_5plus = L3 for all forms; no duplicate specs; per-seed M0, M3, M4, B5 reproduced; meta N6 +0.0426 [+0.0091, +0.0761], C1 +0.0405 [+0.0061, +0.0749] and P1 +0.0458 [+0.0087, +0.0828] reproduced.
Forms by longest attractor length: 1: 1,134; 2: 1,308; 3: 1,156; 4: 944; 5: 537; 6: 366; 7: 192; 8: 96; 9: 31; 10: 11; 11: 4; 12: 1.

## Results: dynamics features against the remaining link (outcome L3; baseline P1 = +0.0458 [+0.0087, +0.0828])

| Added to P1 | Meta partial | Drop vs P1 | Predicted | Call |
|---|---|---|---|---|
| T1 distinct attractor lengths (NDL) | +0.0270 [−0.0103, +0.0643] | **+0.0192 [+0.0048, +0.0335]** (42%) | +0.003 | CARRIES |
| T2 distinct cycle lengths (NDLC) | +0.0143 [−0.0235, +0.0520] | **+0.0308 [+0.0057, +0.0558]** (67%) | +0.003 | CARRIES |
| T3 longest attractor (MAXLEN) | +0.0104 [−0.0275, +0.0483] | **+0.0355 [+0.0004, +0.0705]** (78%) | +0.005 | CARRIES |
| T4 mean cycle length (MLEN) | +0.0154 [−0.0229, +0.0537] | +0.0300 [−0.0050, +0.0651] (66%) | +0.004 | NO_EFFECT |
| **T5 NDL + NDLC + MAXLEN + MLEN** | **+0.0102 [−0.0294, +0.0498]** | +0.0359 [−0.0019, +0.0737] (78%) | +0.008 | NO_EFFECT |
| T6 4 noise columns | +0.0502 [+0.0119, +0.0885] | −0.0032 [−0.0136, +0.0071] | +0.000 | NO_EFFECT |
| T7 cycle-length profile (MECHANICAL) | −0.0053 [−0.0451, +0.0344] | +0.0530 [+0.0019, +0.1041] | — | CARRIES, MECHANICAL |
| T8 cycles of length ≥ 4 (MECHANICAL in part) | +0.0378 [+0.0008, +0.0748] | +0.0073 [−0.0179, +0.0325] | — | NO_EFFECT, MECHANICAL |

T5 against noise: ρ_T6 − ρ_T5 = **+0.0397 [+0.0007, +0.0787]** → BEYOND_NOISE. Final partial T5: **+0.0102 [−0.0294, +0.0498] → ABSORBED** (the interval includes 0).

**Within-F4 correlations (meta):** ρ(Φ, NDL) +0.0963 [+0.0666, +0.1260], ρ(NDL, L3) +0.2641 [+0.2366, +0.2917]; ρ(Φ, NDLC) +0.0625 [+0.0321, +0.0929], ρ(NDLC, L3) +0.5997 [+0.5847, +0.6148];
ρ(Φ, MAXLEN) +0.0931 [+0.0627, +0.1235], ρ(MAXLEN, L3) +0.8282 [+0.8179, +0.8386]; ρ(Φ, MLEN) +0.0909 [+0.0607, +0.1211], ρ(MLEN, L3) +0.8252 [+0.8148, +0.8355].

**Reading.** Unlike the rule-structure features of rounds 19–23, the length features of the attractors are linked to both Φ and long cycles, and each of NDL, NDLC and MAXLEN removes a clear part of the remaining link (42%, 67%, 78%).
The four together leave +0.0102, and the interval includes 0, so by the pre-registered rule the link is ABSORBED; they also beat four noise columns.
**The key caveat is that these features are built from the same attractors as the outcome.** MAXLEN and MLEN correlate +0.83 with L3 and NDLC +0.60, so holding them fixed holds fixed much of what L3 measures; the drop is largely a statement that Φ's link to long cycles runs through how long and how varied the attractors are,
which is close to the outcome itself. It is not evidence of a separate cause. The pre-registered circularity note covered only the cycle-length profile (T7) and NLONG4 (T8); the same concern applies, less directly, to MAXLEN, MLEN and NDLC, and this is disclosed here.

## Hypotheses

H1 **FALSE** (NDL CARRIES); H2 **FALSE** (NDLC CARRIES); H3 **FALSE** (MAXLEN CARRIES); H4 TRUE (MLEN NO_EFFECT, interval includes 0); H5 TRUE (T5 drop lower bound −0.0019 ≤ 0, NO_EFFECT);
H6 TRUE; H7 **FALSE** (T5 is BEYOND_NOISE); H8 **FALSE** (final ABSORBED). **3 of 8 true.** I predicted the length features would behave like the rule-structure features and they did not.

## Deviations

None in procedure. Interpretation caveat on circularity added after seeing the results, as described above.

## Caveats

Four random-form streams, four-node 3-input family only. Length features are computed from the attractors, as is the outcome L3, so the drops partly reflect shared definition rather than an independent explanation. Drop intervals for T3, T4 and T5 are wide (about ±0.035).
Partial correlations, not causal paths. K counts attractors including the long cycles. Fixed-point shares, basins and transient length were not tested, and no seed-71-specific analysis was run; only the four existing seeds were used.
PyPhi: exact IIT 4.0, pinned at b78d0e342, `/workspace/obgs-venv/bin/python`; the environment uses a stub `graphillion` module (disclosed; it does not affect any Φ value). No new PyPhi scoring; no wall-clock timing printed.
