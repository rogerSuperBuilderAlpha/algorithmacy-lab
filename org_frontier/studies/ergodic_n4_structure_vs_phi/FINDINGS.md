# ergodic_n4_structure_vs_phi — findings

**Verdict:** no simple rule-level feature explains basin entropy or attractor count better than Φ's rank does
inside the 2,987 triadic forms. Both measures: `TIE_UNRESOLVED`. Φ still adds something once the best
feature is held fixed: both measures `PHI_ADDS_BEYOND_FEATURE`. 7 of 9 hypotheses supported (H1, H2 refuted).
The one strong link is the mechanical one: the number of fixed points tracks attractor count at ρ 0.72.

Pre-registered features, statistics and predictions: [`hypotheses.md`](hypotheses.md), commit `52fb7615`,
pushed before any code. Script: `study.py` (first commit `438a92de`; a later commit only silences a NumPy
warning and prints the degenerate-feature line; results are identical). Follows #1459.

## Run

- No new PyPhi scoring. Inputs: `results/seed71_stream.csv` and `results/seed89_stream.csv`, copied unchanged
  from #1459; the 2,987 triadic rows (877 + 2,110) are used.
- Environment: PyPhi `1.2.1.dev1470+gb78d0e342` (pinned b78d0e342; used for the gate and 2 spot recomputes).
  **Disclosure:** `graphillion` is a lightweight import stub in this venv (as in earlier runs); no code path
  used here calls it.
- `study.py --quick` runs everything in about 9 s; log in `results/analyze_output.txt`.

## Controls (all PASS)

- Gate: memoryless triadic Φ = 2.000000; sticky dyadic Φ = 0.000000. Spot recompute 2/2.
- 877 + 2,110 = 2,987 triadic forms, no duplicate specs; attractor count and basin entropy recomputed from
  the spec equal the CSV for all 2,987.
- #1459 reproduced: ρ(Φ, entropy) 0.1017, ρ(Φ, count) 0.1486.

## Degenerate feature (disclosed)

**F1 n_constant is 0 in every one of the 2,987 triadic forms** (a constant node makes the whole form
reducible, so no triadic form has one). Its ρ is set to 0 and it never wins the selection. The "number of
nodes that actually depend on their inputs" (4 − F1) is therefore always 4. F5 n_essential_edges is
nearly constant (mean 11.38 of 12) and also carries no signal.

## Features (pooled triadic, mean / sd)

F2 n_canalizing 1.81 / 0.97; F3 mean_bias 0.1318 / 0.0520; F4 net_sensitivity 6.10 / 0.79;
F5 n_essential_edges 11.38 / 0.81; F6 n_fixed_points (benchmark) 0.98 / 0.83.

## Results

Spearman ρ; 95% intervals from 2,000 bootstrap resamples of the 2,987 forms (numpy seed 11); the best feature
is re-selected inside every resample. Δ_F = |ρ(F, M)| − ρ(Φ, M).

| Feature | ρ with entropy | Δ entropy | ρ with count | Δ count |
|---|---|---|---|---|
| Φ | +0.1017 [+0.0644, +0.1369] | — | +0.1486 [+0.1125, +0.1836] | — |
| F1 n_constant | 0 (degenerate) | −0.1017 [−0.1369, −0.0644] | 0 (degenerate) | −0.1486 [−0.1836, −0.1125] |
| F2 n_canalizing | −0.1167 [−0.1526, −0.0807] | +0.0150 [−0.0238, +0.0554] | −0.1212 [−0.1557, −0.0855] | −0.0274 [−0.0645, +0.0122] |
| F3 mean_bias | −0.1134 [−0.1493, −0.0801] | +0.0117 [−0.0218, +0.0468] | −0.1197 [−0.1556, −0.0855] | −0.0289 [−0.0619, +0.0050] |
| **F4 net_sensitivity** | **+0.1298 [+0.0958, +0.1647]** | **+0.0281 [−0.0046, +0.0637]** | **+0.1356 [+0.1022, +0.1698]** | **−0.0130 [−0.0459, +0.0219]** |
| F5 n_essential_edges | +0.0067 [−0.0298, +0.0449] | −0.0951 [−0.1269, −0.0440] | +0.0037 [−0.0316, +0.0408] | −0.1449 [−0.1743, −0.0923] |
| F6 n_fixed_points (benchmark, not in selection) | +0.5987 [+0.5731, +0.6226] | — | +0.7156 [+0.6956, +0.7338] | — |

**Best feature (selection-aware).** F4 net_sensitivity for both measures (chosen in 74.8% of resamples for
entropy, 76.6% for count; F3 and F2 take most of the rest).

| Quantity | Entropy | Count |
|---|---|---|
| `|ρ(best, M)|` | 0.1298 [0.1011, 0.1661] | 0.1356 [0.1064, 0.1703] |
| Δ_M = `|ρ(best, M)|` − ρ(Φ, M) | **+0.0281 [−0.0014, +0.0651]** | **−0.0130 [−0.0419, +0.0230]** |
| partial ρ(Φ, M \| best) | **+0.0412 [+0.0031, +0.0751]** | **+0.0929 [+0.0565, +0.1254]** |
| partial ρ(Φ, M \| all five of S) | +0.0207 [−0.0173, +0.0554] | +0.0759 [+0.0388, +0.1108] |

**Held-out** (feature chosen on the 877 seed-71 triadic forms, measured on the 2,110 seed-89 forms):
- entropy: best = F2 n_canalizing; |ρ| 0.1218 vs ρ(Φ) 0.0983; Δ +0.0235 [−0.0234, +0.0678].
- count: best = F4 net_sensitivity; |ρ| 0.1511 vs ρ(Φ) 0.1511; Δ +0.0001 [−0.0418, +0.0418].

## Hypothesis verdicts

| | Hypothesis | Result | Verdict |
|---|---|---|---|
| H1 | count: `|ρ(best)|` ≥ 0.20 and Δ_count lower bound > 0 | 0.1356; lower −0.0419 | REFUTED |
| H2 | entropy: Δ_entropy lower bound > 0 | lower −0.0014 | REFUTED |
| H3 | held-out Δ point estimate > 0, both measures | +0.0235; +0.0001 | SUPPORTED (count by 0.0001: a tie) |
| H4 | partial ρ(Φ, count \| best) lower > 0 and below 0.1486 | 0.0929 [+0.0565, +0.1254] | SUPPORTED |
| H5 | partial ρ(Φ, entropy \| best) lower > 0 | 0.0412 [+0.0031, +0.0751] | SUPPORTED (lower bound barely above 0) |
| H6 | partial ρ(Φ, count \| all five) lower > 0 | 0.0759 [+0.0388, +0.1108] | SUPPORTED |
| H7 | partial ρ(Φ, entropy \| all five) interval includes 0 | 0.0207 [−0.0173, +0.0554] | SUPPORTED |
| H8 | ρ(F6, count) ≥ 0.40 | 0.7156 | SUPPORTED |
| H9 | same best feature for entropy and count | F4 for both | SUPPORTED |

Prediction: 7/9 correct. The wrong ones were the main claims: I predicted a rule-level feature would
reach |ρ| 0.20–0.25 and beat Φ by about 0.10; the best reached 0.13–0.14 and beat Φ by about 0 (entropy
+0.03, count −0.01). Predicted partial ρ (0.05 entropy, 0.07 count) was close to the actual (0.04, 0.09),
and H3 passing for count is a tie (+0.0001), not a win.

## What this means

1. **Φ's rank is as good a summary as any simple rule-level feature,** within the triadic group. The best of
   five (sensitivity) matches it; none beats it with confidence; the whole gap is within ±0.04.
2. **Φ and sensitivity carry mostly different information.** Holding sensitivity fixed, Φ keeps 0.04
   (entropy) and 0.09 (count) of correlation, both intervals above 0. Holding all five features fixed, Φ
   still keeps 0.08 for count; for entropy it is absorbed (interval includes 0).
3. **The strong link is mechanical.** The number of fixed points correlates at 0.72 with attractor count
   and 0.60 with basin entropy. That is expected (fixed points are attractors) and is not a structural
   explanation. What Φ and the rule-level features each explain a little of is how many fixed points a form
   has; testing that directly is the next step.
4. Caveats: only five static features were tried, two are degenerate or near-degenerate in this set (F1,
   F5); the held-out count comparison is a tie; features were pre-registered but their correlations with Φ
   were not examined.

## Reproduce

```
python org_frontier/studies/ergodic_n4_structure_vs_phi/study.py --quick
```
