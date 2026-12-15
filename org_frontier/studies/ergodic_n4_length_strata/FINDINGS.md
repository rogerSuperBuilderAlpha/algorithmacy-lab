# ergodic_n4_length_strata — findings

**Status: RUN.** No new PyPhi scoring. Inputs: the committed CSVs of seeds 71, 89, 107 and 131 (5,780 triadic forms), copied unchanged from #1521. Hypotheses, placebo construction, models and predicted drops:
[hypotheses.md](hypotheses.md), committed before any code. Numbers come from `results/analyze_output.txt` (`--quick`; no timing printed).
Statistic, design and bootstrap as #1521 (within-F4 partial ρ, 13 F4 levels, 2,000 within-cell resamples, numpy seed 11, fixed-effects meta over the four seeds). All intervals are 95%.

## The circularity, registered in advance

L3 (cycles of length ≥ 3) and the #1521 features (NDL, NDLC, MAXLEN, MLEN) are computed from the same attractors; MAXLEN and MLEN correlate +0.83 with L3 within F4, NDLC +0.60, NDL +0.27. A control that strongly tied to the outcome removes part of it by construction.
This round measures how much, with a **matched placebo** per feature: W = L3 + σ·z (z random normal, numpy default_rng(2030)), with σ set so that W has the same within-F4 Spearman correlation with L3 as the real feature (+0.8283, +0.8249, +0.6014, +0.2682; achieved to four decimals; σ = 0.3677, 0.3821, 0.7797, 1.9655).
A placebo is tied to Φ only through L3. The outcome-free test (an outcome that does not count cycles) was **not run**: every such outcome available from the CSVs is a fixed-point share, basin or transient measure, which this round must stay off.

## Controls (all PASS)

Gate; CSV counts; attractor count and basin entropy recomputed from spec equal the CSV; fixed points = K − cycles; P2 + L3 = C1; Σ node sensitivities = 8·F4; F13 = F9 + F11 + F12; length-list checks; no duplicate specs; per-seed M0, M3, M4, B5 reproduced; meta P1 +0.0458 [+0.0087, +0.0828] reproduced;
the four real-feature drops equal #1521's (+0.0355, +0.0300, +0.0308, +0.0192); each placebo matches its target correlation to within 0.005; placebo bins equal MAXLEN bins in size (1,134 / 1,308 / 1,156 / 944 / 537 / 366 / 335 for bins 1…7+).

## Results (outcome L3; baseline P1 = +0.0458 [+0.0087, +0.0828])

**Real feature versus matched placebo.** Drop vs P1 and the excess of the real feature over its placebo (ρ_Y − ρ_X):

| Feature | Real drop | Placebo drop (predicted) | Placebo drop (observed) | Excess of real over placebo | Call |
|---|---|---|---|---|---|
| MAXLEN | +0.0355 [+0.0004, +0.0705] | +0.020 | +0.0247 [−0.0101, +0.0595] | +0.0109 [−0.0326, +0.0543] | MECHANICAL_ONLY |
| MLEN | +0.0300 [−0.0050, +0.0651] | +0.020 | −0.0066 [−0.0404, +0.0272] | +0.0370 [−0.0068, +0.0808] | MECHANICAL_ONLY |
| NDLC | +0.0308 [+0.0057, +0.0558] | +0.009 | +0.0121 [−0.0109, +0.0352] | +0.0184 [−0.0141, +0.0509] | MECHANICAL_ONLY |
| NDL | +0.0192 [+0.0048, +0.0335] | +0.002 | +0.0021 [−0.0077, +0.0119] | **+0.0175 [+0.0002, +0.0348]** | BEYOND_MECHANICAL |

**Stratified by the longest attractor** (dummies for MAXLEN bins 1, 2, 3, 4, 5, 6, 7+ inside every (seed, F4) cell):

| Model | Meta partial | Drop | Call |
|---|---|---|---|
| K1 = B5 + bins | +0.0535 [+0.0220, +0.0849] | +0.0007 [−0.0387, +0.0402] vs B5 | REMAINS |
| K2 = P1 + bins | +0.0421 [+0.0023, +0.0820] | +0.0046 [−0.0429, +0.0520] vs P1 | REMAINS |
| K2p = P1 + placebo bins | +0.0212 [−0.0192, +0.0615] | +0.0249 [−0.0134, +0.0632] vs P1 | — |

Excess of real bins over placebo bins (ρ_K2p − ρ_K2): −0.0190 [−0.0725, +0.0345] → MECHANICAL_ONLY. Holding the longest-attractor bin fixed does **not** absorb the link, whereas the continuous MAXLEN rank control did in #1521 (+0.0104); see the caveat on the top bin below.

**Information about Φ beyond the outcome**, ρ(Φ, feature | P1 + L3):

| Feature | Real | Placebo |
|---|---|---|
| MAXLEN | +0.0194 [−0.0189, +0.0576] NOT_INFORMATIVE | +0.0108 [−0.0273, +0.0490] |
| MLEN | +0.0132 [−0.0252, +0.0517] NOT_INFORMATIVE | −0.0314 [−0.0685, +0.0057] |
| NDLC | **+0.0392 [+0.0008, +0.0776] INFORMATIVE** | +0.0083 [−0.0288, +0.0455] |
| NDL | **+0.0476 [+0.0099, +0.0852] INFORMATIVE** | +0.0061 [−0.0307, +0.0429] |

**Reading.** (1) Most of the MAXLEN and MLEN drops in #1521 is what any control that tied to L3 would remove: the MAXLEN placebo alone removed +0.0247 of the +0.0355, and for MAXLEN, MLEN and NDLC the real feature is not distinguishable from its placebo (intervals about ±0.04).
(2) The number of distinct attractor lengths (NDL) removes more than its placebo (excess +0.0175, lower bound just above 0), and both NDL and NDLC carry some information about Φ that L3 does not (+0.048, +0.039); MAXLEN and MLEN carry none. So the part of #1521 that is more than shared definition sits in how varied the attractor lengths are, not in how long the longest is.
(3) Within strata of the longest attractor the Φ–long-cycle link stays at about its full size (+0.0421 [+0.0023, +0.0820] after all rule controls), so the link is not simply "forms with a longer longest attractor have both".

## Hypotheses

H1 TRUE (MAXLEN MECHANICAL_ONLY); H2 TRUE (MLEN MECHANICAL_ONLY); H3 **FALSE** (NDLC is MECHANICAL_ONLY, predicted BEYOND_MECHANICAL; lower bound −0.0141); H4 TRUE (NDL BEYOND_MECHANICAL); H5 TRUE (K2 vs K2p MECHANICAL_ONLY);
H6 TRUE (MAXLEN placebo drop +0.0247, inside +0.010 to +0.030); H7 **FALSE** (K1 REMAINS, lower bound +0.0220); H8 **FALSE** (K2 REMAINS, lower bound +0.0023); H9 TRUE (NDL and NDLC INFORMATIVE); H10 TRUE (MAXLEN and MLEN not informative); H11 TRUE (no placebo informative). **8 of 11 true.**
Several correct calls rest on wrong numbers: the MLEN placebo drop was −0.0066 (predicted +0.020) and the K2 drop was +0.0046 (predicted +0.034); those calls were true because the intervals include 0.

## Deviations

None in procedure; hypotheses were committed before code and no amendment was needed. The pre-registered stratified design (bins up to 7+) replaced the earlier idea of stratifying cell by cell in (seed, F4, bin), which leaves too few cells with ≥ 30 forms (25 cells, two seeds only), and used dummies inside the existing (seed, F4) cells instead; this was decided before any result.

## Caveats

Four random-form streams, four-node 3-input family only. **One placebo draw per feature.** At nearly the same target correlation (+0.8283 and +0.8249) the MAXLEN and MLEN placebos removed +0.0247 and −0.0066, so a single draw moves the placebo drop by about ±0.02; the bootstrap holds the draw fixed and does not capture that.
The "excess" calls are therefore imprecise, and BEYOND_MECHANICAL for NDL (lower bound +0.0002) is marginal. The top stratum 7+ pools lengths 7 to 12 (335 forms) and is coarse; the contrast between K2 (+0.0421) and the continuous MAXLEN control X1 (+0.0104) is not resolved here and may reflect that pooling.
Partial correlations, not causal paths. Fixed-point shares, basins, transient length, seed-71-specific analysis and seed 137 were not used. PyPhi: exact IIT 4.0, pinned at b78d0e342, `/workspace/obgs-venv/bin/python`; the environment uses a stub `graphillion` (disclosed; it does not affect any Φ value). No new PyPhi scoring; no wall-clock timing printed.
