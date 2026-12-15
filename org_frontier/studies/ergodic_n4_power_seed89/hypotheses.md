# ergodic_n4_power_seed89 — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1477 left two questions open. (e) The F4-alone masking of Φ's link to fixed points is small and positive in every sample
(+0.0471 on seeds 71+89, +0.0021 on 107, +0.0257 on 131) but never separable from 0 on fresh data. And seed 89's within-F4
ρ(Φ, cycles) is +0.023, against +0.087 (seed 71) and +0.062 (seed 107).

**No new PyPhi scoring.** This study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1477);
Φ comes from those files. Attractors, cycles, fixed points, F4 and F9 are recomputed from each spec by the deterministic
transition map (no PyPhi). The environment still carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion
(disclosed)**; the gate (two PyPhi calls, memoryless Φ = 2 and sticky Φ = 0) is kept as a check of that environment.

## Data

Triadic forms (Φ > 1e-6): seed 71 (877), 89 (2,110), 107 (1,800), 131 (993; the stream stopped at its time guard). All four
pooled = 5,780 triadic forms. Definitions as in #1466–#1477: cycles C1 = attractors of length ≥ 2; fixed points F6 = attractor
count − C1; F4 = net sensitivity as the integer round(8·F4); F9 = n_negative_mutual_pairs.

## (1) Power for (e)

- **Statistic:** Δ = F4-alone pooled within-F4 ρ(Φ, F6) − unstratified ρ(Φ, F6), on the common set of (F4, F9) cells with ≥ 30 forms
  and F4 levels with ≥ 30 forms (#1469/#1471 rule), applied to the **four-seed pool** (pooled over seeds, no seed term).
- **Bootstrap SE:** SD of Δ over 2,000 simple bootstrap resamples of the analysis forms, numpy seed 11.
- **Rule re-applied inside resamples:** the cell rule is fixed from the full pool (not re-chosen per resample), so n scales cleanly.
- **Required n (forms in the analysis set), normal approximation, two-sided 5% test, 80% power:**
  n_req = n_obs · ((1.959964 + 0.841621) · SE_obs / |δ|)², with n_obs = analysis forms.
  Evaluated at δ = the pooled point estimate Δ_pool, and at δ = +0.0471 (#1469).
  Also reported: total triadic forms needed = n_req / (analysis forms / pooled triadic forms), and the multiple of the current pool.
- **Subsampling check (pre-registered):** for fractions f = 0.2, 0.3, ..., 1.0 of the analysis forms, draw 400 subsamples without
  replacement (numpy seed 11), recompute Δ with the cell rule fixed from the full pool; sd_f = SD of the 400 subsample Δ;
  power at f ≈ Φ(δ / sd_f − 1.959964) + Φ(−δ / sd_f − 1.959964). The smallest f (and implied n = f · n_obs) with power ≥ 0.80 is
  reported for each δ, and compared with the normal-approximation n_req. If no f ≤ 1.0 reaches 0.80, "not reached within the pool".
- **Calls:** POWER_SHORT if n_req (at Δ_pool) > current analysis forms; POWER_OK otherwise. Same for δ = 0.0471, reported separately.

## (2) Why seed 89's within-F4 ρ(Φ, cycles) is lower

- **Per-seed statistic (as #1477):** F4 levels with ≥ 100 forms in the pool of seeds 71+89+107; (seed, F4) cells with ≥ 30 forms;
  pooled within-cell ρ(Φ, C1). Expected controls: seed 71 +0.0865, 89 +0.0229, 107 +0.0615. Comparison seeds: 71 and 107.
  Gap G = mean(ρ_71, ρ_107) − ρ_89.
- **E1 F4-level distribution:** level-specific Spearman ρ(Φ, C1) inside each (seed, F4) cell; own-weighted average (weights = cell
  sizes of that seed) and common-weighted average (weights = pooled share of forms in that F4 level over 71+89+107).
  Share explained = 1 − G_common / G_own. EXPLAINS if ≥ 0.5; NOT if ≤ 0.25; PARTIAL otherwise; NOT_APPLICABLE if G_own ≤ 0.
- **E2 range restriction:** SD of Φ and SD of C1 on each seed's analysis forms; ratio R = SD_89 / mean(SD_71, SD_107) for each.
  RESTRICTED if either ratio < 0.90; NOT_RESTRICTED if both ≥ 0.95; MILD otherwise. Also the IQR of Φ and of C1.
- **E3 cycle-length mix:** P2 = cycles of length 2, L3 = cycles of length ≥ 3 (C1 = P2 + L3). Same cells: within-F4 ρ(Φ, P2) and
  ρ(Φ, L3) per seed, and the share of cycles of length ≥ 3. With gaps G_X = mean over 71, 107 minus seed 89:
  BOTH_LOWER if G_P2 ≥ 0.5·G_C1 and G_L3 ≥ 0.5·G_C1 (mix does not single out a type); MIX if one ≥ 0.5·G_C1 and the other ≤ 0.25·G_C1;
  UNCLEAR otherwise; NOT_APPLICABLE if G_C1 ≤ 0.
- **E4 triadic/dyadic composition:** triadic share of scored forms per seed (71, 89, 107; and 131 reported). SIMILAR if the largest
  difference among 71, 89, 107 is < 0.05. Since the statistic uses triadic forms only, SIMILAR means composition cannot explain the gap;
  DIFFERENT means it could, and is then examined by the Φ distribution (reported with E2).
- **E5 sampling noise:** permutation test. Pool triadic forms of seeds 71, 89, 107; keep the observed seed sizes; permute seed labels
  2,000 times (numpy seed 11); recompute the three per-seed statistics with the same F4 levels and cell rule. T = mean(ρ_71, ρ_107) − ρ_89.
  p = (1 + #perm with T_perm ≥ T_obs) / (1 + 2000). NOISE_CONSISTENT if p ≥ 0.05; SEED_DIFFERENCE if p < 0.05.

## (3) Fixed-effects meta-estimate (optional, pre-registered)

Per-seed within-F4 ρ(Φ, C1) for seeds 71, 89, 107, 131, with F4 levels ≥ 100 forms in the four-seed pool and (seed, F4) cells ≥ 30.
SE_s = SD of 2,000 within-cell bootstrap resamples (numpy seed 11). Weights w_s = 1/SE_s²; estimate = Σw ρ / Σw; SE = 1/√Σw;
CI = estimate ± 1.959964·SE. Cochran Q = Σw (ρ − estimate)², df = 3. POSITIVE if the CI lower bound > 0; NOT_POSITIVE otherwise.
The pooled within-(seed, F4) estimate from #1477's rule is reported beside it.

## Hypotheses

- **H1:** At the pooled point estimate, n_req > current analysis forms (POWER_SHORT).
- **H2:** At δ = 0.0471, n_req ≤ current analysis forms (POWER_OK).
- **H3:** E1 is NOT or PARTIAL (F4 distribution does not explain most of the gap).
- **H4:** E2 is NOT_RESTRICTED.
- **H5:** E3 is BOTH_LOWER.
- **H6:** E4 is SIMILAR.
- **H7:** E5 is NOISE_CONSISTENT (p ≥ 0.05).
- **H8:** Meta-estimate is POSITIVE and Cochran Q has p ≥ 0.05.

## Predictions (written before the run)

| Item | Prediction |
|---|---|
| Pooled Δ for (e) | about +0.03 |
| n_req at pooled Δ | 2–4× the current analysis forms |
| n_req at 0.0471 | about 1–2× the current analysis forms |
| E1 | NOT or PARTIAL |
| E2 | NOT_RESTRICTED |
| E3 | BOTH_LOWER |
| E4 | SIMILAR (triadic shares near 0.88–0.92) |
| E5 | NOISE_CONSISTENT, p between 0.1 and 0.5 |
| Meta | about +0.05, CI above 0, Q not significant |

## Controls (fixed here)

Gate; CSV row counts (seed 71: 877 triadic; 89: 2,110; 107: 1,800; 131: 993); attractor count and basin entropy recomputed from spec
equal the CSV for all triadic forms; #1477 per-seed values reproduced (+0.0865, +0.0229, +0.0615); no overlap of specs across the four seeds.

## Not done

No new stream, no catalog.json, MAP.md or root README change.
