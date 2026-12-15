# ergodic_n4_f4_parts — findings

**Verdict:** No single part of F4 reproduces F4's masking as fully as F4 itself, and the parts that come closest are the
**middle** of the sorted node-sensitivity vector, not its extremes. On the 2,629 forms of #1469's common set (F4-alone
+0.0877, unstratified +0.0406): the third-largest node sensitivity (A5) gives +0.0779 [+0.0335, +0.1218] (gain 78% of
F4's, paired rise over no strata +0.0362 [+0.0103, +0.0632]) and the number of sensitive nodes (A3) gives +0.0700
[+0.0286, +0.1124] (62%, rise +0.0294 [+0.0073, +0.0531]); both are `REPRODUCES` by the pre-registered rule (their
difference from F4 includes 0: −0.0103 and −0.0177), but that rule is weak at these sample sizes. The maximum (A1), minimum
(A2), second-largest (A4), range (A6) and number of essential edges (A7) are `NOT_MASKING` (rise over no strata includes 0). The
finest split (full sorted vector, A9; 1,168 forms) gives +0.0949 and is not distinguishable from F4 (−0.0070
[−0.0595, +0.0470]). Secondary: joint (F4, F9) cells beat F4-alone for none of attractor count (−0.0039
[−0.0309, +0.0229]), cycles (+0.0038 [−0.0213, +0.0293]) or mean cycle length (−0.0055 [−0.0349, +0.0235]); and F4-alone
puts the mean-cycle-length link clearly above 0 (+0.0555 [+0.0058, +0.1064]) where the joint cells (+0.0500
[−0.0056, +0.1050]) just missed. 8 of 11 statements true; the one prediction miss is H2.

Pre-registered components, strata, statistics and predictions: [`hypotheses.md`](hypotheses.md), commit `701b863a`, pushed
before any code. Script: [`study.py`](study.py). Follows #1469.

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` and `results/seed89_stream.csv`, copied unchanged from
  #1469; the 2,987 triadic rows (877 + 2,110) are used. Node sensitivities, fixed points and cycles are computed from each
  form's spec; Φ is the exact PyPhi value in the CSV.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 2 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path
  used here calls it.
- `study.py --quick` runs everything in about 110 s; log in `results/analyze_output.txt`.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000. Spot recompute 2/2.
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from the spec equal the
  CSV for all 2,987; attractor count − cycles = fixed points for all; the sum of the four node sensitivities equals F4 for all.
- Unstratified over all forms ρ(Φ, fixed points) +0.0282; #1469 reproduced on the common set (2,629 forms: none +0.0406,
  F4-alone +0.0877, joint +0.0853); #1467's joint-cell ρ(Φ, count) +0.1070 and ρ(Φ, cycles) +0.0389.

## Which part of F4 masks the link? (ρ(Φ, fixed points), common set)

Each row is computed on its own covered forms (levels with ≥ 30 forms), against the unstratified ρ and F4-alone on those same
forms. Gain = (X − none)/(F4 − none). Strata with a positive ρ_s, and Cochran p, in the last column.

| component | strata used / levels, forms | pooled ρ [95%] | X − none [95%] | X − F4-alone [95%] | gain | call | ρ_s positive; Q p |
|---|---|---|---|---|---|---|---|
| F4 (reference) | 13 / 13, 2,629 | +0.0877 [+0.0462, +0.1292] | +0.0471 [+0.0209, +0.0745] | | 1 | | 9/13; 0.3322 (#1469) |
| A1 max node sensitivity | 5 / 6, 2,627 | +0.0329 [−0.0081, +0.0732] | −0.0077 [−0.0228, +0.0073] | −0.0548 [−0.0817, −0.0273] | −0.16 | NOT_MASKING | 5/5; 0.1089 |
| A2 min node sensitivity | 5 / 5, 2,629 | +0.0607 [+0.0196, +0.1034] | +0.0201 [−0.0104, +0.0511] | −0.0270 [−0.0613, +0.0062] | 0.43 | NOT_MASKING | 4/5; 0.3066 |
| A3 number of sensitive nodes (s > 1.5) | 5 / 5, 2,629 | +0.0700 [+0.0286, +0.1124] | +0.0294 [+0.0073, +0.0531] | −0.0177 [−0.0418, +0.0060] | 0.62 | REPRODUCES | 4/5; 0.0204 |
| A4 second-largest | 5 / 6, 2,622 | +0.0659 [+0.0241, +0.1082] | +0.0234 [−0.0032, +0.0496] | −0.0222 [−0.0503, +0.0064] | 0.51 | NOT_MASKING | 5/5; 0.8035 |
| A5 third-largest | 5 / 6, 2,613 | +0.0779 [+0.0335, +0.1218] | +0.0362 [+0.0103, +0.0632] | −0.0103 [−0.0370, +0.0153] | 0.78 | REPRODUCES | 3/5; 0.1292 |
| A6 range | 6 / 10, 2,564 | +0.0418 [−0.0008, +0.0845] | +0.0063 [−0.0174, +0.0294] | −0.0438 [−0.0829, −0.0080] | 0.13 | NOT_MASKING | 6/6; 0.9200 |
| A7 essential edges | 4 / 6, 2,623 | +0.0328 [−0.0132, +0.0763] | −0.0102 [−0.0309, +0.0102] | −0.0569 [−0.0905, −0.0248] | −0.22 | NOT_MASKING | 3/4; 0.0136 |
| A9 full sorted vector | 25 / 190, 1,168 | +0.0949 [+0.0253, +0.1638] | +0.0483 [−0.0041, +0.1000] | −0.0070 [−0.0595, +0.0470] | 0.87 | NOT_MASKING (low power) | 19/25; 0.7202 |

(On each row the "none" and "F4-alone" values are those of its covered forms; they differ from +0.0406 / +0.0877 by at most
0.007 for A1–A5 and A7, and by 0.005 for A6.) The best of A1–A7 by pooled ρ is **A5**.

The A-components have only 4 to 6 strata, so they hold F4's information fixed more coarsely than F4's 13 levels, which
must be kept in mind: a gain ratio below 1 for a coarse stratifier does not by itself mean its feature is the wrong one. A9 is the finest
(25 cells of 190, only 1,168 forms): it comes close to F4 on its forms, and its paired rise over no strata (+0.0483) is
as large as F4's, but at that sample size its interval includes 0.

## Secondary: F4-alone vs joint (F4, F9) cells

| target (forms) | F4-alone [95%] | joint [95%] | joint − F4-alone [95%] |
|---|---|---|---|
| attractor count K (2,629) | +0.1109 [+0.0666, +0.1551]; 9/13 +, Q p 0.1012 | +0.1070 [+0.0599, +0.1542]; 19/27 +, Q p 0.1924 | −0.0039 [−0.0309, +0.0229] |
| cycles C1 (2,629) | +0.0351 [−0.0094, +0.0793]; 10/13 +, Q p 0.4805 | +0.0389 [−0.0098, +0.0866]; 18/27 +, Q p 0.8909 | +0.0038 [−0.0213, +0.0293] |
| mean cycle length C3 (2,084 cycle-bearing) | +0.0555 [+0.0058, +0.1064]; 11/12 +, Q p 0.6926 | +0.0500 [−0.0056, +0.1050]; 17/26 +, Q p 0.7658 | −0.0055 [−0.0349, +0.0235] |

## Hypothesis verdicts

| | statement | result | |
|---|---|---|---|
| H1 | some component of A1–A7 masks (X − none lower bound > 0) | A3, A5 | true |
| H2 | A2 (min) masks | −0.0104 | **false — prediction missed** |
| H3 | A1 (max) masks (predicted not) | −0.0228 | false, as predicted |
| H4 | A7 (essential edges) masks (predicted not) | −0.0309 | false, as predicted |
| H5 | no component exceeds F4 | all X − F4 lower bounds ≤ 0 | true |
| H6 | best component's pooled ρ ≥ 0.07 | A5 +0.0779 | true |
| H7 | best component's X − F4 interval includes 0 | −0.0103 [−0.0370, +0.0153] | true |
| H8 | A9 − F4 includes 0 | [−0.0595, +0.0470] | true |
| H9 | joint − F4-alone for K includes 0 | [−0.0309, +0.0229] | true |
| H10 | same for C1 | [−0.0213, +0.0293] | true |
| H11 | same for C3 | [−0.0349, +0.0235] | true |

Predicted vs observed points for the pooled ρ: A5 0.07 → 0.0779; A2 0.07 → 0.0607; A3 0.06 → 0.0700; A4 0.06 → 0.0659;
A1 0.06 → 0.0329; A6 0.05 → 0.0418; A7 0.05 → 0.0328; X − F4: all A-components inside or at the edge of the predicted
[−0.06, +0.02] range (A1 −0.0548, A7 −0.0569, A6 −0.0438); A9 − F4 0.00 → −0.0070. Secondary differences all inside their
predicted intervals. The only wrong call was H2: I expected the minimum node sensitivity to mask.

## What this means

1. **F4 as a whole is the best stratifier.** No component beats it (H5), and none of the single parts reaches F4's rise over
   no strata with a clean interval.
2. **The middle of the sensitivity vector carries most of it.** The third-largest node sensitivity and the count of nodes
   above average sensitivity reproduce 62% to 78% of F4's gain and are the only two parts whose rise over no strata
   excludes 0. The extremes (largest, smallest), the spread and the number of connections do not. This is a coarse
   comparison: the "REPRODUCES" calls rest on intervals that include 0 and on only 5 strata each, and A3's heterogeneity
   test is flagged (p 0.0204).
3. **F9 adds nothing to F4 for any target.** For attractor count, cycles and mean cycle length the joint cells and F4 alone
   give the same pooled ρ within ±0.006. With F4 alone the mean-cycle-length link is clearly above 0 (11 of 12 strata
   positive; +0.0555 [+0.0058, +0.1064]), which sharpens #1467's borderline +0.0500 [−0.0015, +0.1027]; the two
   are not statistically different (−0.0055).
4. Limits: A-components have 4 to 6 strata; the finest split covers only 1,168 forms; association, not mechanism;
   four-node memoryless forms only.

## Reproduce

```
python org_frontier/studies/ergodic_n4_f4_parts/study.py --quick
```
