# Does any stratifier built from the sorted node sensitivities mask Φ's link to fixed points in both samples?

Round 15 of the ergodicity track. Follows #1469 (F4 masks the link), #1470 (no single part of F4 reproduces it) and #1471
(the F4 masking did not replicate on 1,800 fresh forms). Nine new stratifiers built from the sorted vector of node
sensitivities (v1 ≥ v2 ≥ v3 ≥ v4) are run on **both** the old 2,987-form set (seeds 71 + 89; 2,629-form common set) and the
seed-107 set (1,800 forms; 1,566-form common set), with the same definitions, ≥ 30-form rule and bootstrap as #1469–#1471.

**Verdict: no stratifier masks the link in both samples. Every one that masks in the old sample does nothing clear in the fresh one.**
In the old sample four of the nine new stratifiers have a paired rise over no strata with a lower bound above 0: the pair
(top-two sum, bottom-two sum) B1 +0.0581 [+0.0198, +0.0935], the bottom-two sum alone B3 +0.0486 [+0.0197, +0.0771], the
outer/inner sums B6 +0.0545 [+0.0154, +0.0920] and the middle pair (v2, v3) B5 +0.0351 [+0.0002, +0.0693]. B1, B3 and B6 are
as large as F4's own rise (+0.0471; gain ratios 1.32, 1.06, 1.26; none exceeds F4: every X − F4 lower bound is ≤ 0).
The top-two sum alone (B2 +0.0022), largest-and-smallest (B4 +0.0336 [−0.0025, +0.0681]), (v3, count) (B7 +0.0315
[−0.0014, +0.0660]), and the counts of sensitive nodes at s > 1.0 (N1 +0.0176) and s > 2.0 (N2 −0.0010) do not. In the fresh
sample **none of the eleven stratifiers has a rise over no strata with a lower bound above 0** (range −0.0151 to +0.0274), and
F4 itself is +0.0021 [−0.0340, +0.0405]. The old-minus-fresh difference D has an interval that includes 0 for every stratifier,
F4's being +0.0450 [−0.0015, +0.0907], so the data do not separate "the old-sample masking was chance" from "it is real and
the fresh sample is too small to see it". 10 of the 11 non-F4 stratifiers have a smaller rise in the fresh sample than in the
old one. For B1, B3, B6 and F4 what differs between the samples is mostly the no-strata ρ rather than the within-stratum ρ: stratified ρ is +0.0877 (F4)
and +0.0909 to +0.0987 (B1, B3, B6) in the old sample against +0.0722 and +0.0685 to +0.0834 in the fresh one, whereas the
no-strata ρ on the same forms is +0.036 to +0.046 in the old sample and +0.060 to +0.082 in the fresh one. 5 of 13 statements
true; 12 of 13 predictions right (H6 missed).

Pre-registered stratifiers, strata rule, call rules and predictions: [`hypotheses.md`](hypotheses.md), commit `fbf7692c`, pushed before
any code. Script: [`study.py`](study.py).

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` and `results/seed89_stream.csv` (copied unchanged from
  #1469/#1470; 877 + 2,110 triadic rows) and `results/seed107_stream.csv` (copied unchanged from #1471; 1,953 scored forms, 1,800
  triadic; md5 checked against the raw file on branch `study/dec13-ergo-n4-fresh-replication`). Node sensitivities, fixed points
  and cycles are computed from each form's spec; Φ is the exact PyPhi value in the CSVs.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 2 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path used here calls it.
- `study.py --quick` runs everything in a single process (422 s on the heavily loaded shared machine it was written on); log in
  `results/analyze_output.txt`. Bootstrap: 2,000 resamples, `numpy.random.default_rng(11)`, percentile 95%.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000. Spot recompute 2/2 (first triadic row of seed 71 and of seed 107).
- OLD 877 + 2,110 = 2,987 and FRESH 1,800 triadic forms, no duplicate specs, no overlap between them; attractor count and
  basin entropy recomputed from the spec equal the CSV for all; attractor count − cycles = fixed points; the sum of the four node
  sensitivities equals F4 for all.
- All-forms ρ(Φ, fixed points): OLD +0.0282, FRESH +0.0509.
- #1469 on OLD: 2,629 forms, none +0.0406, F4-alone +0.0877. #1470 on OLD: A5 +0.0779 on 2,613 forms, N3 (A3) +0.0700 on 2,629 forms.
  #1471 on FRESH: 1,566 forms, none +0.0701, F4-alone +0.0722.

## Old sample (2,629-form common set): ρ(Φ, fixed points)

Each row is computed on its own covered forms (levels with ≥ 30 forms), against the unstratified ρ and F4-alone on those same
forms. Gain = (X − none)/(F4 − none) on those forms.

| stratifier | strata used / levels, forms | pooled ρ [95%] | X − none [95%] | X − F4-alone [95%] | gain vs F4 | call | strata ρ_s > 0; Cochran p |
|---|---|---|---|---|---|---|---|
| F4 (reference) | 13 / 13, 2,629 | +0.0877 [+0.0462, +0.1292] | +0.0471 [+0.0209, +0.0745] | | | | 9/13; 0.3322 |
| B1 (v1+v2, v3+v4) | 30 / 75, 2,246 | +0.0943 [+0.0430, +0.1424] | +0.0581 [+0.0198, +0.0935] | +0.0141 [-0.0176, +0.0426] | 1.32 | REPRODUCES | 21/30; 0.0133 |
| B2 v1+v2 (two largest) | 8 / 12, 2,586 | +0.0391 [-0.0047, +0.0840] | +0.0022 [-0.0202, +0.0249] | -0.0482 [-0.0751, -0.0234] | 0.04 | NOT_MASKING | 5/8; 0.2627 |
| B3 v3+v4 (two smallest) | 8 / 10, 2,610 | +0.0909 [+0.0446, +0.1317] | +0.0486 [+0.0197, +0.0771] | +0.0027 [-0.0235, +0.0288] | 1.06 | REPRODUCES | 6/8; 0.1826 |
| B4 (v1, v4) | 15 / 25, 2,514 | +0.0693 [+0.0217, +0.1168] | +0.0336 [-0.0025, +0.0681] | -0.0165 [-0.0533, +0.0188] | 0.67 | NOT_MASKING | 12/15; 0.9115 |
| B5 (v2, v3) middle two | 12 / 25, 2,501 | +0.0806 [+0.0338, +0.1282] | +0.0351 [+0.0002, +0.0693] | -0.0048 [-0.0380, +0.0289] | 0.88 | REPRODUCES | 8/12; 0.8928 |
| B6 (v1+v4, v2+v3) | 25 / 64, 2,285 | +0.0987 [+0.0488, +0.1504] | +0.0545 [+0.0154, +0.0920] | +0.0113 [-0.0153, +0.0384] | 1.26 | REPRODUCES | 16/25; 0.5329 |
| B7 (v3, nodes s>1.5) | 11 / 15, 2,585 | +0.0728 [+0.0228, +0.1211] | +0.0315 [-0.0014, +0.0660] | -0.0153 [-0.0493, +0.0176] | 0.67 | NOT_MASKING | 7/11; 0.1912 |
| N1 nodes s>1.0 | 3 / 4, 2,622 | +0.0601 [+0.0200, +0.1013] | +0.0176 [-0.0059, +0.0410] | -0.0281 [-0.0590, +0.0023] | 0.39 | NOT_MASKING | 3/3; 0.3499 |
| N2 nodes s>2.0 | 3 / 3, 2,629 | +0.0396 [-0.0020, +0.0811] | -0.0010 [-0.0208, +0.0194] | -0.0481 [-0.0787, -0.0176] | -0.02 | NOT_MASKING | 3/3; 0.9981 |
| N3 nodes s>1.5 (ref) | 5 / 5, 2,629 | +0.0700 [+0.0286, +0.1124] | +0.0294 [+0.0073, +0.0531] | -0.0177 [-0.0418, +0.0060] | 0.62 | REPRODUCES | 4/5; 0.0204 |
| A5 v3 (ref) | 5 / 6, 2,613 | +0.0779 [+0.0335, +0.1218] | +0.0362 [+0.0103, +0.0632] | -0.0103 [-0.0370, +0.0153] | 0.78 | REPRODUCES | 3/5; 0.1292 |

## Fresh sample, seed 107 (1,566-form common set): ρ(Φ, fixed points)

The gain ratio is not shown: F4's own rise on these forms is within ±0.025 of 0, so the ratio is meaningless.

| stratifier | strata used / levels, forms | pooled ρ [95%] | X − none [95%] | X − F4-alone [95%] | gain vs F4 | call | strata ρ_s > 0; Cochran p |
|---|---|---|---|---|---|---|---|
| F4 (reference) | 12 / 12, 1,566 | +0.0722 [+0.0112, +0.1310] | +0.0021 [-0.0340, +0.0405] | | | | 11/12; 0.3960 |
| B1 (v1+v2, v3+v4) | 20 / 70, 1,105 | +0.0729 [-0.0029, +0.1407] | +0.0134 [-0.0370, +0.0614] | +0.0210 [-0.0163, +0.0570] | n/a | NOT_MASKING | 12/20; 0.5356 |
| B2 v1+v2 (two largest) | 7 / 12, 1,513 | +0.0834 [+0.0248, +0.1401] | +0.0053 [-0.0218, +0.0328] | +0.0108 [-0.0243, +0.0467] | n/a | NOT_MASKING | 6/7; 0.1308 |
| B3 v3+v4 (two smallest) | 8 / 10, 1,553 | +0.0834 [+0.0253, +0.1400] | +0.0108 [-0.0248, +0.0456] | +0.0115 [-0.0220, +0.0458] | n/a | NOT_MASKING | 7/8; 0.2926 |
| B4 (v1, v4) | 14 / 24, 1,465 | +0.0664 [+0.0033, +0.1293] | -0.0151 [-0.0608, +0.0304] | -0.0103 [-0.0600, +0.0382] | n/a | NOT_MASKING | 12/14; 0.5366 |
| B5 (v2, v3) middle two | 9 / 24, 1,403 | +0.0804 [+0.0154, +0.1455] | +0.0072 [-0.0356, +0.0497] | -0.0040 [-0.0520, +0.0419] | n/a | NOT_MASKING | 8/9; 0.9590 |
| B6 (v1+v4, v2+v3) | 19 / 61, 1,215 | +0.0685 [-0.0080, +0.1460] | -0.0123 [-0.0712, +0.0466] | +0.0089 [-0.0358, +0.0509] | n/a | NOT_MASKING | 12/19; 0.2377 |
| B7 (v3, nodes s>1.5) | 10 / 15, 1,526 | +0.0985 [+0.0321, +0.1620] | +0.0274 [-0.0185, +0.0711] | +0.0267 [-0.0233, +0.0760] | n/a | NOT_MASKING | 6/10; 0.4881 |
| N1 nodes s>1.0 | 3 / 4, 1,562 | +0.0697 [+0.0163, +0.1218] | -0.0027 [-0.0321, +0.0273] | -0.0051 [-0.0467, +0.0399] | n/a | NOT_MASKING | 3/3; 0.6839 |
| N2 nodes s>2.0 | 3 / 3, 1,566 | +0.0620 [+0.0063, +0.1213] | -0.0080 [-0.0334, +0.0185] | -0.0101 [-0.0517, +0.0315] | n/a | NOT_MASKING | 3/3; 0.4750 |
| N3 nodes s>1.5 (ref) | 4 / 5, 1,541 | +0.0773 [+0.0188, +0.1324] | +0.0099 [-0.0193, +0.0404] | +0.0052 [-0.0304, +0.0419] | n/a | NOT_MASKING | 3/4; 0.4525 |
| A5 v3 (ref) | 5 / 6, 1,554 | +0.0854 [+0.0287, +0.1448] | +0.0118 [-0.0241, +0.0491] | +0.0134 [-0.0267, +0.0542] | n/a | NOT_MASKING | 4/5; 0.5639 |

## Across samples

D = (X − none) in the old sample − (X − none) in the fresh sample; the two bootstraps are independent and subtracted draw by draw.
CONSISTENT would mean a lower bound > 0 in both samples; no stratifier qualifies.

| stratifier | old X − none | fresh X − none | D = old − fresh | verdict | direction |
|---|---|---|---|---|---|
| F4 (reference) | +0.0471 [+0.0209, +0.0745] | +0.0021 [-0.0340, +0.0405] | +0.0450 [-0.0015, +0.0907] | OLD_ONLY | SAME_DIRECTION |
| B1 (v1+v2, v3+v4) | +0.0581 [+0.0198, +0.0935] | +0.0134 [-0.0370, +0.0614] | +0.0447 [-0.0176, +0.1040] | OLD_ONLY | SAME_DIRECTION |
| B2 v1+v2 (two largest) | +0.0022 [-0.0202, +0.0249] | +0.0053 [-0.0218, +0.0328] | -0.0031 [-0.0381, +0.0320] | NEITHER | SAME_DIRECTION |
| B3 v3+v4 (two smallest) | +0.0486 [+0.0197, +0.0771] | +0.0108 [-0.0248, +0.0456] | +0.0378 [-0.0074, +0.0820] | OLD_ONLY | SAME_DIRECTION |
| B4 (v1, v4) | +0.0336 [-0.0025, +0.0681] | -0.0151 [-0.0608, +0.0304] | +0.0488 [-0.0083, +0.1055] | NEITHER | DIFFERENT_DIRECTION |
| B5 (v2, v3) middle two | +0.0351 [+0.0002, +0.0693] | +0.0072 [-0.0356, +0.0497] | +0.0279 [-0.0304, +0.0820] | OLD_ONLY | SAME_DIRECTION |
| B6 (v1+v4, v2+v3) | +0.0545 [+0.0154, +0.0920] | -0.0123 [-0.0712, +0.0466] | +0.0668 [-0.0049, +0.1341] | OLD_ONLY | DIFFERENT_DIRECTION |
| B7 (v3, nodes s>1.5) | +0.0315 [-0.0014, +0.0660] | +0.0274 [-0.0185, +0.0711] | +0.0041 [-0.0489, +0.0594] | NEITHER | SAME_DIRECTION |
| N1 nodes s>1.0 | +0.0176 [-0.0059, +0.0410] | -0.0027 [-0.0321, +0.0273] | +0.0203 [-0.0178, +0.0578] | NEITHER | DIFFERENT_DIRECTION |
| N2 nodes s>2.0 | -0.0010 [-0.0208, +0.0194] | -0.0080 [-0.0334, +0.0185] | +0.0070 [-0.0265, +0.0394] | NEITHER | DIFFERENT_DIRECTION |
| N3 nodes s>1.5 (ref) | +0.0294 [+0.0073, +0.0531] | +0.0099 [-0.0193, +0.0404] | +0.0195 [-0.0199, +0.0587] | OLD_ONLY | SAME_DIRECTION |
| A5 v3 (ref) | +0.0362 [+0.0103, +0.0632] | +0.0118 [-0.0241, +0.0491] | +0.0244 [-0.0201, +0.0693] | OLD_ONLY | SAME_DIRECTION |

## Hypothesis verdicts

| | statement | result | |
|---|---|---|---|
| H1 | B1 masks in OLD | +0.0581 [+0.0198, +0.0935] | true |
| H2 | B1 masks in FRESH (predicted not) | +0.0134 [−0.0370, +0.0614] | false, as predicted |
| H3 | B2 masks in OLD (predicted not) | +0.0022 [−0.0202, +0.0249] | false, as predicted |
| H4 | B3 masks in OLD | +0.0486 [+0.0197, +0.0771] | true |
| H5 | N1 (s > 1.0) masks in OLD (predicted not) | +0.0176 [−0.0059, +0.0410] | false, as predicted |
| H6 | N2 (s > 2.0) masks in OLD | −0.0010 [−0.0208, +0.0194] | **false — prediction missed** |
| H7 | some new stratifier masks in both samples (predicted not) | none | false, as predicted |
| H8 | N3 masks in FRESH (predicted not) | +0.0099 [−0.0193, +0.0404] | false, as predicted |
| H9 | A5 masks in FRESH (predicted not) | +0.0118 [−0.0241, +0.0491] | false, as predicted |
| H10 | ≥ 9 of 11 non-F4 stratifiers have a smaller FRESH rise than OLD rise | 10 of 11 (exception B2: +0.0053 vs +0.0022) | true |
| H11 | no new stratifier exceeds F4 in either sample | all X − F4 lower bounds ≤ 0 | true |
| H12 | B1 − F4 in OLD includes 0 | +0.0141 [−0.0176, +0.0426] | true |
| H13 | D for F4 has lower bound > 0 (predicted not) | +0.0450 [−0.0015, +0.0907] | false, as predicted (lower bound −0.0015) |

Predicted vs observed: B1 − none OLD +0.04 → +0.0581; B1 − none FRESH 0.00 → +0.0134; B2 − none OLD +0.02 → +0.0022;
B3 − none OLD +0.03 → +0.0486; N1 − none OLD +0.01 → +0.0176; N2 − none OLD +0.02 → −0.0010; B1 − F4 OLD 0.00 → +0.0141;
every new stratifier's FRESH rise lies inside the predicted [−0.05, +0.05] (−0.0151 to +0.0274). B1's pooled ρ in OLD was
predicted 0.08 [0.04, 0.12] and came in at +0.0943 [+0.0430, +0.1424].

## What this means

1. **The old-sample masking does not carry over.** Six of the eleven non-F4 stratifiers (B1, B3, B5, B6, N3, A5) mask in the old
   sample, none in the fresh one. With 9 new stratifiers × 2 samples and no multiplicity correction, a lower bound above 0 in one
   sample is weak evidence; requiring both samples is what makes the call strict.
2. **The sums of the sorted vector do as well as F4, not better.** B1 (top-two sum, bottom-two sum) is a refinement of F4 and
   gains +0.0141 [−0.0176, +0.0426] over it in the old sample; B3 (the bottom-two sum alone) reaches F4's level (+0.0027 above it).
   The top-two sum alone (B2) does nothing (+0.0022), so in the old sample the weaker half of the sorted vector carries the
   masking and the stronger half does not. This is a pattern in one sample, not a finding that survives the fresh one.
3. **Counts of sensitive nodes are not a stable stratifier.** In the old sample the count at s > 1.5 gives +0.0294, at s > 1.0
   +0.0176 and at s > 2.0 −0.0010; in the fresh sample all three are within ±0.011 of 0.
4. **Unresolved, not refuted.** D includes 0 for every stratifier (F4's lower bound is only −0.0015), so the two samples do not
   differ clearly. A second fresh seed is the way to settle whether F4's old-sample rise is real.
5. Limits: B1, B4, B5, B6 and B7 cover fewer forms in the fresh sample (1,105 to 1,526 of 1,566) and their calls are
   coverage-limited; association, not mechanism; four-node memoryless forms only.

## Reproduce

```
python org_frontier/studies/ergodic_n4_sorted_sensitivity/study.py --quick
```
