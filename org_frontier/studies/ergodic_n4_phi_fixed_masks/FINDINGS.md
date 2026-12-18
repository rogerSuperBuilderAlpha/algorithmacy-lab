# ergodic_n4_phi_fixed_masks — findings

**Verdict:** **F4 alone masks Φ's link to fixed points; F9 does not.** On the 2,629 forms of #1468's 27 (F4, F9) cells, the
pooled within-stratum ρ(Φ, fixed points) is +0.0877 [+0.0462, +0.1292] with F4 levels as strata, against +0.0406
[+0.0015, +0.0783] with no strata (paired rise +0.0471 [+0.0209, +0.0745]), and essentially equal to the joint
cells' +0.0853 (joint − F4: −0.0024 [−0.0288, +0.0257]). With F9 values as strata it is +0.0037 [−0.0379, +0.0452], lower
than with no strata (paired −0.0368 [−0.0562, −0.0177]): F9 does not hide the link and removes part of it. F4 beats F9
by +0.0840 [+0.0498, +0.1185]; the joint cells beat F9 by +0.0816 [+0.0528, +0.1136]. Overall call `F4_ONLY`; the
joint cells are not needed. Adding F2, F3 or F7 to the cell definition changes nothing (each paired difference
includes 0). 8 of 12 statements true; the prediction missed on H5 and H8.

Pre-registered strata, statistics and predictions: [`hypotheses.md`](hypotheses.md), commit `965a6f74`, pushed before
any code. Script: [`study.py`](study.py). Follows #1468.

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` and `results/seed89_stream.csv`, copied unchanged from
  #1468; the 2,987 triadic rows (877 + 2,110) are used. Fixed points and all rule features are computed from each
  form's spec; Φ is the exact PyPhi value in the CSV.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 2 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path
  used here calls it.
- `study.py --quick` runs everything in about 80 s; log in `results/analyze_output.txt` (per-stratum values included).

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000. Spot recompute 2/2.
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from the
  spec equal the CSV for all 2,987; attractor count − cycles = fixed points for all.
- Unstratified over all forms: ρ(Φ, fixed points) +0.0282 (#1463).
- #1468 reproduced: 27 cells, 2,629 forms; joint pooled ρ(Φ, fixed points) +0.0853; unstratified on the same forms +0.0406.

## The strata

Common set: the 2,629 forms of the 27 joint cells. F4-only strata: 13 F4 levels (4.750 to 7.750; 31 to 364 forms each,
all ≥ 30). F9-only strata: **3 values only (0, 1, 2; 1,324, 979 and 326 forms)**, because F9 = 3, 4, 5 occur only in cells
below 30 forms. So the F9 sign and heterogeneity results rest on 3 strata.

## Pooled within-stratum ρ(Φ, fixed points), common set, 2,629 forms

| scheme | pooled ρ [95%] | strata | strata + / − | Cochran Q p |
|---|---|---|---|---|
| none (unstratified) | +0.0406 [+0.0015, +0.0783] | 1 | | |
| F4 alone | +0.0877 [+0.0462, +0.1292] | 13 | 9 / 4 (69.2%) | 0.3322 (df 12) |
| F9 alone | +0.0037 [−0.0379, +0.0452] | 3 | 2 / 1 | 0.2695 (df 2) |
| joint (F4, F9), #1468 | +0.0853 [+0.0382, +0.1311] | 27 | 21 / 6 | 0.4378 (df 26) |

Paired differences (same resamples):

| comparison | value [95%] |
|---|---|
| F4 alone − none | +0.0471 [+0.0209, +0.0745] |
| F9 alone − none | −0.0368 [−0.0562, −0.0177] |
| F4 alone − F9 alone | +0.0840 [+0.0498, +0.1185] |
| joint − F4 alone | −0.0024 [−0.0288, +0.0257] |
| joint − F9 alone | +0.0816 [+0.0528, +0.1136] |
| joint − none | +0.0448 [+0.0111, +0.0790] |

Per F4 level ρ_s ranges from −0.076 (F4 7.500, n 73) to +0.181 (F4 5.500, n 260); inside F9 strata it is +0.004, −0.000
and +0.101 (F9 = 0, 1, 2). Full values are in the log.

## Secondary: adding F2, F3 or F7 to the (F4, F9) cells

Cells with ≥ 30 forms of the common set; each scheme compared with the (F4, F9)-cell ρ on the same forms.

| scheme | cells used / occupied | forms | pooled ρ [95%] | (F4, F9) cells, same forms | paired difference [95%] |
|---|---|---|---|---|---|
| S1 (F4, F9, F2) | 34 / 96 | 1,942 | +0.0835 [+0.0237, +0.1378] | +0.0884 | −0.0049 [−0.0333, +0.0215] |
| S2 (F4, F9, F3) | 35 / 105 | 1,914 | +0.0753 [+0.0194, +0.1315] | +0.0736 | +0.0017 [−0.0334, +0.0375] |
| S3 (F4, F9, F7) | 33 / 89 | 1,983 | +0.0583 [−0.0009, +0.1174] | +0.0676 | −0.0093 [−0.0357, +0.0171] |
| S4 (F4, F9, F2, F3, F7) | 7 / 475 | 279 | +0.0916 [−0.0440, +0.2210] | +0.0916 | +0.0000 (identical cells) |

S4 covers only 279 forms and its seven cells coincide with joint cells, so it says nothing (descriptive only).

## Supplement (descriptive): single-feature strata on the full pool

F4-only on 2,917 forms (14 levels with ≥ 30): +0.0748 [+0.0325, +0.1149] against +0.0342 without strata (paired
+0.0406 [+0.0135, +0.0664]); 11 of 14 positive. F9-only on 2,965 forms (4 values): −0.0077 [−0.0471, +0.0321] against
+0.0291 (paired −0.0369 [−0.0565, −0.0169]). Same picture as the common set.

## Hypothesis verdicts

| | statement | result | |
|---|---|---|---|
| H1 | F4-only pooled ρ lower bound > 0 | +0.0462 | true |
| H2 | F4-only pooled ρ ≥ 0.06 | +0.0877 | true |
| H3 | F4-only − none, lower bound > 0 (F4 masks) | +0.0209 | true |
| H4 | F9-only − none, lower bound > 0 (predicted not) | −0.0562 | false, as predicted |
| H5 | F4-only − F9-only, lower bound > 0 (predicted not) | +0.0498 | **true — prediction missed** |
| H6 | joint − F4-only, lower bound > 0 (predicted not) | −0.0288 | false, as predicted |
| H7 | joint − F9-only, lower bound > 0 | +0.0528 | true |
| H8 | ≥ 70% of F4 strata positive | 9/13 = 69.2% | **false — prediction missed (by one stratum)** |
| H9 | F4 Cochran p ≥ 0.05 | 0.3322 | true |
| H10 | all 3 F9 strata positive (predicted not) | 2/3 | false, as predicted |
| H11 | F9 Cochran p ≥ 0.05 | 0.2695 | true |
| H12 | each of S1–S3 paired difference includes 0 | all three include 0 | true |

Predicted vs observed points: F4-only 0.07 → 0.0877; F9-only 0.04 → 0.0037; F4 − none 0.03 → 0.0471; **F9 − none 0.00 →
−0.0368 (outside the predicted interval)**; **F4 − F9 0.03 → 0.0840 (outside)**; joint − F4 0.01 → −0.0024; joint − F9
0.04 → 0.0816; secondary differences all inside [−0.04, 0.04]. The prediction was right about F4 and wrong about
how little F9 would do: I expected it to be neutral and it lowers the link.

## What this means

1. **F4 does the masking.** Holding net sensitivity fixed alone raises Φ's link to fixed points from +0.0406 to
   +0.0877, and adding F9 on top gains nothing (−0.0024). The joint cells' +0.0853 in #1468 was F4's doing.
2. **F9 does not hide the link; it carries part of it.** Inside F9 strata the link is about 0, below the unstratified
   value, so part of the raw correlation comes from differences between F9 levels rather than from within them. The
   direction of that between-level part was not examined here.
3. **F2, F3 and F7 are not extra maskers.** Adding any of them to the cells moves nothing beyond noise.
4. Limits: only 3 F9 strata in the common set; F4 strata are consistent in sign in 9 of 13 (borderline, with wide
   per-stratum intervals not computed); association, not mechanism; four-node memoryless forms only.

## Reproduce

```
python org_frontier/studies/ergodic_n4_phi_fixed_masks/study.py --quick
```
