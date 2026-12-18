# ergodic_n4_phi_fixed_points — findings

**Verdict:** within the 2,987 pooled triadic forms, Φ's rank barely predicts the number of fixed points at all
(ρ +0.0282 [−0.0080, +0.0627]), and a richer rule feature, the number of negative two-way feedback pairs
(F9), predicts it clearly better (|ρ| 0.1667). Fixed points do **not** mediate Φ's link to attractor count or
basin entropy: controlling for them makes the link to count *stronger* (+0.1486 → +0.1840), and leaves entropy
unchanged (+0.1017 → +0.1060). Calls: primary rule features `TIE_UNRESOLVED`; extended set
`FEATURES_BEAT_PHI`; count `NO_MEDIATION`; entropy `NO_MEDIATION`. 6 of 10 hypotheses supported.

Pre-registered features, statistics and predictions: [`hypotheses.md`](hypotheses.md), commit `4c0841ec`,
pushed before any code. Script: `study.py` (commit `5db0c4b5`). Follows #1461.

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` and `results/seed89_stream.csv`, copied unchanged
  from #1461; the 2,987 triadic rows (877 + 2,110) are used.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 2 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path
  used here calls it.
- `study.py --quick` runs everything in about 8 s; log in `results/analyze_output.txt`.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000. Spot recompute 2/2.
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from the
  spec equal the CSV for all 2,987.
- #1461 reproduced: ρ(Φ, entropy) 0.1017, ρ(Φ, count) 0.1486, ρ(F4, entropy) 0.1298, ρ(F4, count) 0.1356,
  ρ(F6, entropy) 0.5987, ρ(F6, count) 0.7156.
- No pre-registered feature was degenerate (F1 and F5 were already left out).

## Fixed points in the pool

Number of fixed points per form: 0 in 915 forms, 1 in 1,329, 2 in 628, 3 in 107, 4 in 7, 5 in 1
(mean 0.98, sd 0.83).

## (1) Does Φ predict the number of fixed points better than rule features?

Spearman ρ with F6 = n_fixed_points; 95% intervals from 2,000 bootstrap resamples (numpy seed 11), the best
feature re-selected inside every resample. **Δ = ρ(Φ, F6) − |ρ(F, F6)|; Δ > 0 means Φ is better.**

| Feature | ρ with F6 | ρ(Φ, F) | Δ vs Φ |
|---|---|---|---|
| Φ | +0.0282 [−0.0080, +0.0627] | — | — |
| F2 n_canalizing (P) | +0.0224 | −0.4192 | +0.0058 [−0.0547, +0.0547] |
| F3 mean_bias (P) | +0.0129 | −0.5727 | +0.0152 [−0.0474, +0.0549] |
| F4 net_sensitivity (P) | −0.0452 | +0.5130 | −0.0170 [−0.0788, +0.0437] |
| F7 n_unate_nodes | +0.0411 | −0.3239 | −0.0129 [−0.0697, +0.0425] |
| F8 n_mutual_pairs | −0.0495 | +0.0953 | −0.0214 [−0.0729, +0.0335] |
| **F9 n_negative_mutual_pairs** | **−0.1667** | −0.1849 | **−0.1386 [−0.1853, −0.0936]** |
| F10 mean_density | −0.0002 | −0.0101 | +0.0280 [−0.0292, +0.0532] |

| Comparison | best feature | max `|ρ(F, F6)|` | Δ |
|---|---|---|---|
| Primary set P (F2–F4) | F4 (chosen in 88.9% of resamples) | 0.0452 [0.0151, 0.0799] | −0.0170 [−0.0788, +0.0398] |
| Extended set R (all 7) | **F9** (chosen in 100% of resamples) | **0.1667 [0.1316, 0.2015]** | **−0.1386 [−0.1853, −0.0936]** |

Held-out (best in R chosen on the 877 seed-71 forms: F9; measured on the 2,110 seed-89 forms): |ρ| 0.1896 vs
ρ(Φ, F6) 0.0412; Δ −0.1485 [−0.2014, −0.0952].

Does Φ add anything for F6 once features are held fixed? Partial ρ(Φ, F6 | best of P) = +0.0599
[+0.0238, +0.0932]; partial ρ(Φ, F6 | all of R) = +0.0666 [+0.0313, +0.1016].

## (2) Do fixed points mediate Φ's link to the outcomes?

| Outcome M | ρ(Φ, M) | ρ(F6, M) | partial ρ(Φ, M \| F6) | share mediated = 1 − partial / raw |
|---|---|---|---|---|
| basin entropy | +0.1017 [+0.0644, +0.1369] | +0.5987 [+0.5731, +0.6226] | **+0.1060 [+0.0701, +0.1399]** | −0.0419 [−0.3245, +0.1580] |
| attractor count | +0.1486 [+0.1125, +0.1836] | +0.7156 [+0.6956, +0.7338] | **+0.1840 [+0.1497, +0.2176]** | −0.2379 [−0.4876, −0.0573] |

## Hypothesis verdicts

| | Hypothesis | Result | Verdict |
|---|---|---|---|
| H1 | ρ(Φ, F6) lower bound > 0 | +0.0282, lower −0.0080 | REFUTED |
| H2 | Δ_P interval includes 0 | −0.0170 [−0.0788, +0.0398] | SUPPORTED |
| H3 | Δ_R upper bound < 0 | −0.1386 [−0.1853, −0.0936] | SUPPORTED |
| H4 | partial ρ(Φ, count \| F6) lower bound > 0 | +0.1840, lower +0.1497 | SUPPORTED |
| H5 | partial ρ(Φ, entropy \| F6) lower bound > 0 | +0.1060, lower +0.0701 | SUPPORTED |
| H6 | share mediated, count, in [0.20, 0.60] | −0.2379 | REFUTED |
| H7 | share mediated, entropy, in [0.40, 0.85] | −0.0419 | REFUTED |
| H8 | partial ρ(Φ, F6 \| best of P) lower bound > 0 | +0.0599, lower +0.0238 | SUPPORTED |
| H9 | partial ρ(Φ, F6 \| all of R) includes 0 | +0.0666 [+0.0313, +0.1016] | REFUTED |
| H10 | best feature in R is one of F7–F10 | F9 | SUPPORTED |

Prediction: of the six I committed to (H1, H2, H3, H4, H6, H10), four were right; H1 and H6 were wrong. H5,
H7, H8, H9 were registered as coin-flips (H5, H8 held; H7, H9 did not). Predicted ρ(Φ, F6) 0.12 [0.08, 0.16];
actual 0.0282. Predicted partial ρ(Φ, count | F6) 0.09; actual 0.1840. The main surprise: I expected Φ's link to
be partly explained by fixed points, but it is the opposite.

## What this means

1. **Φ says almost nothing about how many fixed points a triadic form has** (ρ 0.03, interval includes 0).
   The structural source is feedback: forms with more negative two-way feedback pairs have fewer fixed
   points (ρ −0.17), as expected from the classic feedback-loop argument. Φ is more related to the other
   features (ρ(Φ, F3) −0.57, ρ(Φ, F4) +0.51, ρ(Φ, F2) −0.42) than to fixed points.
2. **Fixed points are not the road from Φ to the outcomes.** Holding fixed points constant makes Φ's link to
   attractor count stronger, 0.149 → 0.184 (a suppressor effect), and leaves entropy at 0.10. So Φ's
   weak link must come from the attractors that are not fixed points, the cycles. That is the testable
   next step: Φ against the number of cycles and against the outcomes with fixed points removed.
3. Fixed points still carry most of the raw link between rules and outcomes (ρ 0.60–0.72), but that part
   is mechanical, and independent of Φ in this set.
4. Caveats: the suppressor effect is a partial-correlation result, not a causal claim; richer features
   were pre-registered but only seven were tried; H3's winning feature (F9) was the one I predicted.

## Reproduce

```
python org_frontier/studies/ergodic_n4_phi_fixed_points/study.py --quick
```
