# ergodic_n4_attractor_lengths — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1515 found that, within F4, Φ's link to cycles of length ≥ 3 (L3) is +0.0458 [+0.0087, +0.0828] after all rule-structure controls (model P1 = C1 + NPN profile; C1 = N6 + coarse class profile). Loops, node-level profiles, coarse function classes and NPN classes have not moved it.
This study asks whether **dynamics features that are not rule counts** carry it: the number of distinct attractor lengths, and the distribution of cycle lengths.

**No new PyPhi scoring.** The study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1515, md5 checked). Φ, attractor count K and basin entropy H are CSV columns; attractor lengths, cycle lengths, F4 and every structural feature are recomputed from each spec by the deterministic transition map.
The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an environment check. Work dir /workspace/ergo-r24, single process (--jobs 2 limit respected).

## Data, design and statistic (fixed here; same as #1515)

- Triadic forms (Φ > 1e-6): seeds 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. L3 = cycles of length ≥ 3.
- Within F4: F4 levels with ≥ 100 forms in the pool; (seed, F4) cells with ≥ 30 forms (13 levels; 11 / 13 / 13 / 11 cells; 799 / 2,029 / 1,730 / 917 forms).
- **Partial correlation per seed:** within every cell rank the variables and controls (average ranks), centre, regress the centred ranks of both variables on the centred ranks of the controls (least squares, cell-specific; rank-deficient control sets handled by the minimum-norm solution), keep residuals;
  the seed's value is the Pearson correlation of the residuals pooled over the seed's cells. Bootstrap: 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and seed (paired); per-seed 95% percentile intervals; SE = bootstrap SD.
  **Meta-analysis:** fixed effects over the four seeds, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3). Paired differences are bootstrapped and meta-analyzed the same way.
- **Baseline P1** (as #1515): C1 + NPN profile, meta +0.0458 [+0.0087, +0.0828].

## Dynamics features (exact definitions; from the attractors of the deterministic map only)

Attractors are the cycles of the synchronous map; a fixed point is a cycle of length 1.
- **NDL** = number of distinct attractor lengths in the form (fixed points count as length 1).
- **NDLC** = number of distinct lengths among the form's cycles of length ≥ 2.
- **MAXLEN** = length of the longest attractor.
- **MLEN** = mean length of the form's cycles of length ≥ 2 (0 if the form has no cycle).
- **NLONG4** = number of cycles of length ≥ 4.
- **Cycle-length profile CLP** = (n_2, n_3, n_4, n_5plus): number of cycles of length exactly 2, exactly 3, exactly 4, and 5 or more.
- Not used: basin sizes, basin shares, fixed-point shares, transient length (parallel study), and any seed-71-specific analysis.
- **Circularity note (registered):** L3 = n_3 + n_4 + n_5plus, so the cycle-length profile contains the outcome. Models that use CLP or NLONG4 as controls of ρ(Φ, L3) are reported, but a control that is part of the outcome removes the outcome's own variation by construction; such a result is labelled **MECHANICAL** and is not read as an explanation. NDL, NDLC, MAXLEN and MLEN are not parts of L3, although they are related to it.
- **Noise calibration:** 4 independent standard-normal columns drawn once with numpy default_rng(2029) for the pooled 5,780 forms in order (seeds 71, 89, 107, 131; CSV order), travelling with their forms in every resample. Four columns match the four profile controls.

## Models and call rules

Outcome L3, Φ as x. Baseline P1.
- **T1** P1 + NDL. **T2** P1 + NDLC. **T3** P1 + MAXLEN. **T4** P1 + MLEN. **T5** P1 + NDL + NDLC + MAXLEN + MLEN (4 controls). **T6** P1 + 4 noise columns.
- **T7** P1 + CLP (4 controls; MECHANICAL by construction). **T8** P1 + NLONG4 (MECHANICAL in part, since NLONG4 ≤ L3).
- Drop vs P1 = ρ_P1 − ρ_model (paired). **CARRIES** if the meta drop's lower bound > 0; **RAISES** if its upper bound < 0; otherwise NO_EFFECT. T7 and T8 are reported with the MECHANICAL label whatever the call.
- **BEYOND_NOISE** (T5): paired ρ_T6 − ρ_T5 has meta lower bound > 0. **Final:** T5 REMAINS if its meta partial's lower bound > 0, otherwise ABSORBED.
- Descriptive within F4 (meta): ρ(Φ, x) and ρ(x, L3) for NDL, NDLC, MAXLEN, MLEN.
- Controls reproduced: M0, M3, M4, B5 per seed as before; N6 meta +0.0426 [+0.0091, +0.0761]; C1 meta +0.0405 [+0.0061, +0.0749]; P1 meta +0.0458 [+0.0087, +0.0828]; attractor lengths sum-check: number of attractors = K.

## Hypotheses and predicted drops (written before the run)

| ID | Model | Predicted drop vs P1 | Hypothesis |
|---|---|---|---|
| H1 | T1 NDL | +0.003 | not CARRIES |
| H2 | T2 NDLC | +0.003 | not CARRIES |
| H3 | T3 MAXLEN | +0.005 | not CARRIES |
| H4 | T4 MLEN | +0.004 | not CARRIES |
| H5 | T5 four length features | +0.008 | not CARRIES |
| H6 | T6 4 noise columns | +0.000 | not CARRIES |
| H7 | T5 vs T6 | T5 drop minus noise drop about +0.008 | not BEYOND_NOISE |
| H8 | T5 final partial | about +0.038 | REMAINS |

## Not done

No new stream, no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output. Only the four existing seeds are used.
