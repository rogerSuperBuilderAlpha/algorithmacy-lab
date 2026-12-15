# ergodic_n4_phi_fixed_cells — findings

**Verdict:** Φ's surviving link to attractor count **does sit with fixed points**. Inside the 27 (F4, F9) cells with at
least 30 forms (2,629 of 2,987 forms; the same cells as #1467), the pooled within-cell ρ(Φ, fixed points) is
+0.0853 [+0.0421, +0.1294] (`SURVIVES`), with 21 of 27 cells positive and no sign that the cells differ (Cochran
Q p = 0.4378). That is more than twice the +0.0406 the same forms show without cells (paired difference
+0.0448 [+0.0126, +0.0762]), and it explains the puzzle: over all 2,987 forms ρ(Φ, fixed points) is only +0.0282,
and it rises once F4 and F9 are held fixed (which of the two matters was not tested). Fixed points do not clearly
carry more of Φ's link than cycles do, though: ρ_cell(Φ, fixed points) − ρ_cell(Φ, cycles) = +0.0465
[−0.0264, +0.1169]. Within cells, the partial ρ(Φ, count | cycles) is +0.1000 [+0.0569, +0.1441] (cycles take
almost nothing away from +0.1070), while ρ(Φ, count | fixed points) is +0.0656 [+0.0182, +0.1136]. All 7
hypotheses came out as predicted: H1–H5 and H7 true, H6 false.

Pre-registered cells, statistics and predictions: [`hypotheses.md`](hypotheses.md), commit `90fa953f`, pushed before
any code. Script: [`study.py`](study.py). Follows #1467.

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` and `results/seed89_stream.csv`, copied unchanged from
  #1467; the 2,987 triadic rows (877 + 2,110) are used. Fixed points, cycles, F4 and F9 are computed from each
  form's spec; Φ is the exact PyPhi value in the CSV.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 2 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path
  used here calls it.
- `study.py --quick` runs everything in about 20 s; log in `results/analyze_output.txt` (per-cell values at the end).

## A note on the request

"Attractor count minus cycles" is the number of fixed points exactly (checked for all 2,987 forms), so the two
requested targets are one. The separate question, what is left of Φ's link to attractor count after cycles are taken
out, is answered by the within-cell partial correlation.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000. Spot recompute 2/2.
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from the
  spec equal the CSV for all 2,987; attractor count − cycles = fixed points for all.
- Unstratified, all forms: ρ(Φ, count) +0.1486, ρ(Φ, cycles) +0.1556, ρ(Φ, fixed points) +0.0282 (#1463).
- #1467 reproduced: 27 cells, 2,629 forms; pooled within-cell ρ(Φ, count) +0.1070 and ρ(Φ, cycles) +0.0389.

## Φ within (F4, F9) cells

Pooled within-cell ρ with a stratified-bootstrap 95% interval, the unstratified ρ on the same 2,629 forms, ratio,
cells with each sign, and Cochran's Q (df 26).

| target | pooled within-cell ρ [95%] | unstratified, same forms | ratio | cells + / − | Cochran Q p | call |
|---|---|---|---|---|---|---|
| fixed points F6 | +0.0853 [+0.0421, +0.1294] | +0.0406 | 2.103 | 21 / 6 | 0.4378 | SURVIVES |
| cycles C1 (from #1467) | +0.0389 [−0.0080, +0.0847] | +0.1262 | 0.308 | 18 / 9 | 0.8909 | ABSORBED |
| attractor count K (from #1467) | +0.1070 [+0.0616, +0.1543] | +0.1359 | 0.787 | 19 / 8 | 0.1924 | SURVIVES |

Paired comparisons (same resamples):

| comparison | value [95%] |
|---|---|
| ρ_cell(Φ, F6) − ρ_unstratified(Φ, F6), same forms | +0.0448 [+0.0126, +0.0762] |
| ρ_cell(Φ, F6) − ρ_cell(Φ, C1) | +0.0465 [−0.0264, +0.1169] |

Partials inside cells: ρ(Φ, K | C1) +0.1000 [+0.0569, +0.1441]; ρ(Φ, K | F6) +0.0656 [+0.0182, +0.1136]
(descriptive; no hypothesis on the second).

## Hypothesis verdicts

| | statement | result | |
|---|---|---|---|
| H1 | pooled ρ(Φ, F6) lower bound > 0 | +0.0421 | true |
| H2 | pooled ρ(Φ, F6) ≥ 0.05 | +0.0853 | true |
| H3 | ≥ 70% of defined cells positive | 21/27 = 77.8% | true |
| H4 | Cochran p ≥ 0.05 | 0.4378 | true |
| H5 | within-cell minus unstratified ρ(Φ, F6): lower bound > 0 | +0.0126 | true |
| H6 | ρ_cell(Φ, F6) − ρ_cell(Φ, C1): lower bound > 0 (predicted not to hold) | −0.0264 | false, as predicted |
| H7 | partial ρ(Φ, K \| C1) lower bound > 0 and ≥ 0.07 | +0.0569, +0.1000 | true |

Predicted vs observed points: ρ_cell(Φ, F6) 0.07 → 0.0853; unstratified 0.03 → 0.0406; within-minus-raw 0.04 →
0.0448; F6 − C1 0.03 → 0.0465; partial given C1 0.10 → 0.1000; partial given F6 0.07 → 0.0656. Every point fell
inside its predicted interval.

## What this means

1. **Yes: the link sits with fixed points.** Φ's within-cell link to fixed points (+0.0853) accounts for what is left
   of its link to attractor count once F4 and F9 are fixed, while its link to cycles is not clearly above zero.
2. **The small raw number was hiding it.** Φ's raw correlation with fixed points (+0.0282 over all forms,
   +0.0406 on these forms) rises to +0.0853 inside cells, a paired rise of +0.0448 (interval above 0). A
   likely reason is that F4 and F9 relate to Φ and to fixed points in opposite directions (F9 predicts fewer fixed points
   in #1464), but this study did not separate F4 from F9 or test that; it is the first backlog item.
3. **Cycles remove almost nothing, fixed points remove about two fifths.** Holding cycles fixed moves the
   within-cell count link from +0.1070 to +0.1000; holding fixed points fixed moves it to +0.0656. (Simple
   arithmetic on the reported numbers, not a pre-registered share.)
4. **But "fixed points beat cycles" is not shown.** Their difference includes 0 (+0.0465 [−0.0264, +0.1169]).
5. Limits: cells hold 30 to 195 forms each, so per-cell ρ are noisy and the pooled value is the statistic; 358 forms
   in sparse cells are excluded; association, not mechanism; four-node memoryless forms only.

## Reproduce

```
python org_frontier/studies/ergodic_n4_phi_fixed_cells/study.py --quick
```
