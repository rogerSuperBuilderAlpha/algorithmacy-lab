# ergodic_n4_length_strata — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why, and the circularity stated up front

#1521 found that, within F4, four attractor-length features (NDL distinct attractor lengths, NDLC distinct cycle lengths, MAXLEN longest attractor, MLEN mean cycle length) took the remaining Φ–L3 link from P1 = +0.0458 [+0.0087, +0.0828] to +0.0102 [−0.0294, +0.0498].
L3 (the number of cycles of length ≥ 3) and these features are computed from the **same attractors**. MAXLEN and MLEN correlate about +0.83 with L3 within F4, NDLC +0.60, NDL +0.26. A control that is that strongly tied to the outcome removes part of the outcome's variation
**by construction**, whether or not it has anything to do with Φ. This study asks how much of #1521's drop is that mechanical removal, and whether the features carry anything about Φ that L3 does not.

**Circularity, registered:** (i) the matched-placebo design below is the primary separation; (ii) the stratified-by-MAXLEN adjustment still conditions on a function of the outcome's own attractors, so a fall in its partial is not read as explanation without the matched placebo; (iii) an outcome that does not count cycles is **not tested**: every such dynamics outcome available from the committed CSVs is a fixed-point share, basin or transient-length measure, which are off limits while parallel studies cover them.

**No new PyPhi scoring.** The study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1521, md5 checked); seed 137 is not used. Φ, K and H are CSV columns; everything else is recomputed from each spec by the deterministic transition map.
The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls) is kept as an environment check. Work dir /workspace/ergo-r25, single process (--jobs 2 limit respected).

## Data, design and statistic (fixed here; same as #1521)

- Triadic forms (Φ > 1e-6): seeds 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. L3 = cycles of length ≥ 3.
- Within F4: 13 F4 levels with ≥ 100 forms in the pool; (seed, F4) cells with ≥ 30 forms (11 / 13 / 13 / 11 cells; 799 / 2,029 / 1,730 / 917 forms).
- **Partial correlation per seed:** within every cell rank the variables and controls (average ranks), centre, regress the centred ranks of both variables on the centred ranks of the controls (least squares, cell-specific; rank-deficient control sets handled by the minimum-norm solution), keep residuals;
  the seed's value is the Pearson correlation of the residuals pooled over the seed's cells. Bootstrap: 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and seed (paired); per-seed 95% percentile intervals; SE = bootstrap SD.
  **Meta-analysis:** fixed effects over the four seeds, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3). Paired differences are bootstrapped and meta-analyzed the same way.
- **Baselines:** B5 (K, H, F9, F11, F12, F14, F2, F3, F7) meta +0.0536 [+0.0219, +0.0852]; P1 (B5 + 15 node-level + coarse class profile + NPN profile) meta +0.0458 [+0.0087, +0.0828].

## Matched placebos (the circularity calibration)

For each real feature f in {MAXLEN, MLEN, NDLC, NDL} build a **placebo** W_f = L3 + σ_f · z_f, where z_f is a standard-normal column drawn once for the pooled 5,780 forms (numpy default_rng(2030), four columns, CSV order, seeds 71, 89, 107, 131), travelling with its form in every resample.
σ_f is the value, found by 60 steps of bisection on log σ over [0.01, 20], at which the pooled within-cell Spearman correlation of W_f with L3 (pooled centred ranks inside the 48 (seed, F4) cells) equals the same quantity for the real feature f. The placebo is tied to Φ **only through L3**, so it shows what a control with that
strength of tie to the outcome removes mechanically. Printed: σ_f, target and achieved correlation. Stratification placebo: the pooled forms are cut into seven bins by the quantiles of W_MAXLEN so that the bin proportions equal those of MAXLEN (bins 1, 2, 3, 4, 5, 6, 7+), giving placebo bin dummies.
The expected mechanical effect: if W is tied to Φ only through L3 and has within-F4 correlation r with L3, the partial ρ(Φ, L3 | W) is about ρ(Φ, L3)·√(1 − r²); this is the source of the predicted placebo drops below.

## Models and call rules

Outcome L3, Φ as x unless stated. **Real-feature models (reproduce #1521):** X1 P1 + MAXLEN; X2 P1 + MLEN; X3 P1 + NDLC; X4 P1 + NDL. **Placebo models:** Y1 P1 + W_MAXLEN; Y2 P1 + W_MLEN; Y3 P1 + W_NDLC; Y4 P1 + W_NDL.
**Stratified adjustment:** MB = dummy columns for MAXLEN bins 2, 3, 4, 5, 6, 7+ (bin 1 = all-fixed-point forms is the reference); K1 = B5 + MB; K2 = P1 + MB; K2p = P1 + the six placebo bin dummies PB. (Within each (seed, F4) cell the dummies remove the bin means, i.e. a within-F4 × MAXLEN-bin analysis.)
**Information beyond the outcome:** Q_f = ρ(Φ, f | P1 + L3) for the four real features, and Qp_f = ρ(Φ, W_f | P1 + L3) for the four placebos (x = Φ, y = the feature).
- Drop vs P1 = ρ_P1 − ρ_model (paired). **CARRIES** if the meta drop's lower bound > 0, otherwise NO_EFFECT (RAISES if the upper bound < 0).
- **Beyond mechanical** for feature f: paired ρ_Yf − ρ_Xf (the excess drop of the real feature over its placebo). **BEYOND_MECHANICAL** if its meta lower bound > 0; **BELOW_MECHANICAL** if its upper bound < 0; otherwise **MECHANICAL_ONLY**. The stratified model is judged the same way against K2p.
- **Final** for K1 and K2: ABSORBED_BY_STRATA if the meta partial's lower bound ≤ 0, otherwise REMAINS.
- **INFORMATIVE** (Q and Qp): meta lower bound > 0.
- Controls reproduced: M0, M3, M4, B5 per seed; meta P1; X1–X4 drops vs P1 equal #1521's (T3 +0.0355, T4 +0.0300, T2 +0.0308, T1 +0.0192); the placebo calibration reaches its target to within 0.005.

## Hypotheses and predicted values (written before the run)

| ID | Item | Predicted | Hypothesis |
|---|---|---|---|
| H1 | X1 MAXLEN vs Y1 | placebo drop +0.020, real +0.0355, excess +0.015 | MECHANICAL_ONLY |
| H2 | X2 MLEN vs Y2 | placebo drop +0.020, real +0.0300, excess +0.010 | MECHANICAL_ONLY |
| H3 | X3 NDLC vs Y3 | placebo drop +0.009, real +0.0308, excess +0.022 | BEYOND_MECHANICAL |
| H4 | X4 NDL vs Y4 | placebo drop +0.002, real +0.0192, excess +0.018 | BEYOND_MECHANICAL |
| H5 | K2 vs K2p | placebo drop +0.020, K2 drop +0.034 | MECHANICAL_ONLY |
| H6 | Y1 placebo drop (point estimate) | +0.020 | between +0.010 and +0.030 |
| H7 | K1 final partial | about +0.015 | ABSORBED_BY_STRATA |
| H8 | K2 final partial | about +0.012 | ABSORBED_BY_STRATA |
| H9 | Q for NDL and NDLC | positive | both INFORMATIVE |
| H10 | Q for MAXLEN and MLEN | about zero | neither INFORMATIVE |
| H11 | Qp for all four placebos | zero by construction | none INFORMATIVE |

## Not done

No new stream; no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output. No outcome that does not count cycles (see circularity note), no fixed-point shares, basins, transient length, no seed-71-specific analysis, and no seed 137.
