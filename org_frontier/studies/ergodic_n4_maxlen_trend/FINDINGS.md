# ergodic_n4_maxlen_trend — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1539. Hypotheses, controls and call rules:
[hypotheses.md](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`, which runs the gate, controls and all analyses; no timing printed). Two runs of the analysis (before one cosmetic wording change to a printed line) gave identical output; the final code was run once more and differs only in that line.
Design and statistic as #1539 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds). All intervals are 95%.

## Question

#1539: the continuous MAXLEN control (X1) leaves +0.0104 of the within-F4 Φ–L3 partial, while exact-length dummies (K3) leave +0.0413, almost the baseline P1 = +0.0458. Every control is ranked within its (seed, F4) cell, and the within-cell rank of MAXLEN is constant within each length, so it lies in the span of the exact-length dummies. The dummies can represent every function of MAXLEN and are the more flexible control.
This round adds the continuous MAXLEN rank on top of the exact-length dummies (K5) and compares a rank control that is constant within each length (STEP, the pooled mid-rank of MAXLEN) with the continuous control.

## Controls (all PASS)

Gate; CSV counts; attractor recomputation checks; no duplicate specs; per-seed M0, M3, M4, B5 reproduced; meta P1 +0.0458 [+0.0087, +0.0828], X1 +0.0104 and K3 +0.0413 reproduced; placebo length bins equal the MAXLEN lengths in size.

## Results

| Model | Meta partial |
|---|---|
| P1 (baseline) | +0.0458 [+0.0087, +0.0828] |
| X1 P1 + continuous MAXLEN | +0.0104 [−0.0275, +0.0483] |
| XS P1 + STEP (constant within each length) | +0.0104 [−0.0275, +0.0483] |
| K3 P1 + exact-length dummies | +0.0413 [+0.0013, +0.0814] |
| **K5 P1 + exact-length dummies + continuous MAXLEN** | **+0.0413 [+0.0013, +0.0814]** |
| K6 P1 + placebo length dummies | +0.0248 [−0.0158, +0.0654] |
| E0 no controls | +0.0732 [+0.0431, +0.1033] |
| E1 continuous MAXLEN only | −0.0053 [−0.0356, +0.0251] |
| E2 exact-length dummies only | +0.0537 [+0.0246, +0.0828] |

Paired differences:

| Comparison | Meta difference | Call |
|---|---|---|
| K5 − K3 | −0.0000 [−0.0000, +0.0000] | REDUNDANT |
| XS − X1 | +0.0000 [+0.0000, +0.0000] | SAME_AS_CONTINUOUS |
| K3 − X1 (gap) | +0.0289 [−0.0129, +0.0707] | GAP_NOT_SHOWN |
| K5 − X1 | +0.0289 [−0.0129, +0.0707] | — |
| K6 − X1 | +0.0135 [−0.0341, +0.0611] | — |
| K6 − K3 | −0.0147 [−0.0697, +0.0403] | — |
| E2 − E1 (no P1) | **+0.0582 [+0.0253, +0.0911]** | — |

Cells: K3 uses a median of 44–45 control columns per cell; median forms per cell are 74 (seed 71), 169 (seed 89), 119 (seed 107) and 81 (seed 131); 5 cells have columns ≥ forms − 2.

**Reading.** Adding the continuous MAXLEN rank on top of the exact-length dummies changes nothing (K5 = K3 exactly, in every seed and every resample), and the rank control that is constant within each length reproduces the continuous control exactly. So the continuous control carries no information that the dummies lack; the dummies are the more flexible control.
The gap therefore cannot be "the continuous control removes more MAXLEN information". It is the more flexible control that leaves **more** of the link: with P1 the dummies leave +0.0413 against +0.0104, and without P1 the dummies leave +0.0537 against −0.0053 (difference +0.0582 [+0.0253, +0.0911]).
The placebo length dummies, which have the same number of columns and are tied to L3 as strongly as MAXLEN, leave +0.0248, between the two. This is consistent with the dummy columns absorbing variation in Φ and L3 that is not the MAXLEN trend, but the study does not separate that from other causes; the paired gap with P1 (+0.0289) has an interval that includes 0.

## Hypotheses

H1 TRUE (K5 vs K3 REDUNDANT); H2 TRUE (XS vs X1 SAME_AS_CONTINUOUS); H3 **FALSE** (gap K3 − X1 is +0.0289 but its paired interval [−0.0129, +0.0707] includes 0, so GAP_NOT_SHOWN); H4 TRUE (K5 within 0.002 of K3);
H5 TRUE (E2 +0.0537 > E1 −0.0053); H6 TRUE (K6 +0.0248 < K3 +0.0413); H7 TRUE (5 cells with columns ≥ forms − 2). **6 of 7 true.**

## Deviations

None in the design. Two implementation errors were fixed before the recorded run: a missing column list (MLEN, NDLC, NDL) and a leftover block from the #1539 template; and the paired-difference routine failed when two models were identical in every resample, which was handled by reporting the exact difference. A cosmetic "nan" in one printed Q value was replaced by "not defined" (this changed one printed line only). None of these changed a hypothesis or a model.

## Caveats

Four random-form streams, four-node 3-input family only. The paired gap between K3 and X1 with P1 is +0.0289 with an interval that includes 0; the gap is clear only without P1 (+0.0582 [+0.0253, +0.0911]). Why the flexible dummy control leaves more of the link is not settled here. Partial correlations, not causal paths. Fixed-point shares, basins, transient length, seed-71-specific analysis and seed 137 were not used.
PyPhi: exact IIT 4.0, pinned at b78d0e342, `/workspace/obgs-venv/bin/python`; the environment uses a stub `graphillion` (disclosed; it does not affect any Φ value). No new PyPhi scoring; no wall-clock timing printed.
