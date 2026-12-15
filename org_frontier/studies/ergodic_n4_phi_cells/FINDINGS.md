# ergodic_n4_phi_cells — findings

**Verdict:** Φ's link to attractor count survives holding **both** F4 and F9 fixed: inside the 27 (F4, F9) cells with at
least 30 forms (2,629 of 2,987 forms), the pooled within-cell ρ(Φ, attractor count) is +0.1070 [+0.0616, +0.1543],
79% of the +0.1359 seen on the same forms without cells (`SURVIVES`); 19 of 27 cells are positive and no
heterogeneity is detected (Cochran Q p = 0.1924). For mean cycle length the pooled within-cell ρ is +0.0500
[−0.0015, +0.1027] over 26 cells (2,084 cycle-bearing forms): 75% of the unstratified value, but the interval
touches 0 (`ABSORBED` by the pre-registered rule, by 0.0015). The secondary split: Φ tracks cycles of length ≥ 3
(+0.0577 [+0.0112, +0.1027], `SHRINKS`, 47% of the unstratified +0.1240) and does not track period-2 cycles
(−0.0119 [−0.0588, +0.0358]), but the paired difference (+0.0695 [−0.0074, +0.1469]) includes 0. 9 of 11
statements true; H3 (the C3 lower bound above 0) is false, and H11 is false as predicted.

Pre-registered cells, statistics and predictions: [`hypotheses.md`](hypotheses.md), commit `9d19bf27`, pushed before
any code. Script: [`study.py`](study.py). Follows #1466.

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` and `results/seed89_stream.csv`, copied unchanged from
  #1466 (originally #1463); the 2,987 triadic rows (877 + 2,110) are used. Cycle measures, F4 and F9 are computed
  from each form's spec; Φ is the exact PyPhi value in the CSV.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 2 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path
  used here calls it.
- `study.py --quick` runs everything in about 30 s; log in `results/analyze_output.txt` (per-cell values at the end).

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000. Spot recompute 2/2.
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from the
  spec equal the CSV for all 2,987; fixed points + cycles = attractor count and period-2 + longer cycles = cycles
  for all.
- Unstratified: ρ(Φ, K) +0.1486, ρ(Φ, C1) +0.1556, ρ(Φ, C3) +0.0775 (2,382 cycle-bearing forms).
- #1466 reproduced with its own rule (F4 levels ≥ 100 forms): within-F4 ρ(Φ, K) +0.1003, ρ(Φ, C1) +0.0380,
  ρ(Φ, C3) +0.0658.

## The cells

The pool occupies 73 (F4, F9) cells; F9 takes the values 0 to 5. The rule fixed before any code (≥ 30 forms) gives
27 cells covering 2,629 forms (358 forms in the other 46 cells are left out). For mean cycle length, 26 of those
27 cells also have ≥ 30 cycle-bearing forms: 2,084 of the 2,105 cycle-bearing forms in the 27 cells are used.
No cell had an undefined ρ_s.

## Φ within (F4, F9) cells

Pooled within-cell ρ with stratified-bootstrap 95% interval, the unstratified ρ on the same forms, the survival
ratio, the number of cells with each sign, and Cochran's Q.

| target | pooled within-cell ρ [95%] | unstratified, same forms | ratio | cells + / − | Cochran Q p | call |
|---|---|---|---|---|---|---|
| attractor count K (primary) | +0.1070 [+0.0616, +0.1543] | +0.1359 | 0.787 | 19 / 8 | 0.1924 (df 26) | SURVIVES |
| mean cycle length C3 (primary, 26 cells) | +0.0500 [−0.0015, +0.1027] | +0.0663 | 0.755 | 17 / 9 | 0.7658 (df 25) | ABSORBED |
| cycles of length ≥ 3, L3 (secondary) | +0.0577 [+0.0112, +0.1027] | +0.1240 | 0.465 | 20 / 7 | 0.8242 (df 26) | SHRINKS |
| cycles of length 2, P2 (secondary) | −0.0119 [−0.0588, +0.0358] | +0.0110 | n/a | 8 / 19 | 0.3144 (df 26) | ABSORBED |
| all cycles C1 (tertiary, no hypothesis) | +0.0389 [−0.0080, +0.0847] | +0.1262 | 0.308 | 18 / 9 | 0.8909 (df 26) | ABSORBED |
| L3 − P2, paired | +0.0695 [−0.0074, +0.1469] | | | | | |

Compare #1466 (different forms; F4 only): K +0.1003, C3 +0.0658, C1 +0.0380. Adding F9 to the conditioning moves
K up slightly and C3 down slightly; neither move is larger than the intervals.

## Hypothesis verdicts

| | statement | result | |
|---|---|---|---|
| H1 | pooled ρ(Φ, K) lower bound > 0 | +0.0616 | true |
| H2 | pooled ρ(Φ, K) ≥ 0.07 | +0.1070 | true |
| H3 | pooled ρ(Φ, C3) lower bound > 0 | −0.0015 | **false** |
| H4 | pooled ρ(Φ, C3) ≥ 0.04 | +0.0500 | true |
| H5 | ≥ 70% of defined cells positive for K | 19/27 = 70.4% | true (barely) |
| H6 | > 50% of cells positive for C3 | 17/26 = 65.4% | true |
| H7 | Cochran p ≥ 0.05 for K | 0.1924 | true |
| H8 | Cochran p ≥ 0.05 for C3 | 0.7658 | true |
| H9 | (secondary) pooled ρ(Φ, L3) lower bound > 0 | +0.0112 | true |
| H10 | (secondary) pooled ρ(Φ, P2) interval includes 0 | [−0.0588, +0.0358] | true |
| H11 | (secondary) L3 − P2 interval excludes 0 (predicted not to) | [−0.0074, +0.1469] | false, as predicted |

Prediction: H1–H10 true, H11 false. Observed: H3 is the only miss, by 0.0015. Every point estimate fell inside its
predicted interval (K 0.09 → 0.1070; C3 0.05 → 0.0500; L3 0.06 → 0.0577; P2 0.03 → −0.0119; L3 − P2 0.03 → 0.0695).

## What this means

1. **What Φ keeps about attractor count is not F4 or F9.** With both held fixed the link is still +0.1070, about
   four-fifths of what the same forms show without cells, with the same sign in 19 of 27 cells and no sign that the
   cells differ. This is the only target where Φ's link clearly survives both features.
2. **That link is not mostly cycles.** Inside the same cells Φ's link to the number of cycles is +0.0389, interval
   including 0 (tertiary, no hypothesis), so the remaining link to attractor count is likely to sit with fixed
   points. That was not tested here.
3. **Cycle length is borderline.** The point estimate (+0.0500) is close to #1466's within-F4 value (+0.0658), and
   its interval stops 0.0015 short of excluding zero. A larger sample is needed to settle it; this study does not
   show that Φ tracks cycle length beyond F4 and F9, and does not show that it doesn't.
4. **Long cycles versus period-2.** Φ's link to cycles is carried by cycles of length ≥ 3 (+0.0577, lower bound above 0)
   and is absent for period-2 cycles (−0.0119). But the two intervals overlap and their paired difference includes
   0, so the split is suggestive, not established.
5. Limits: 27 cells with 30 to 195 forms each are small, so per-cell ρ values are noisy (the pooled value is the
   statistic); 358 forms in sparse cells are excluded; association, not mechanism; four-node memoryless forms only.

## Reproduce

```
python org_frontier/studies/ergodic_n4_phi_cells/study.py --quick
```
