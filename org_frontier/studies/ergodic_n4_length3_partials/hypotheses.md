# ergodic_n4_length3_partials — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1483 found that Φ's within-F4 link to cycles runs through cycles of length ≥ 3 (four-seed fixed-effects meta ρ(Φ, L3) = +0.0732
[+0.0431, +0.1033]) and not through length-2 cycles (−0.0119 [−0.0415, +0.0176]). This study asks **why**: is the link to long cycles carried by
the attractor count K, by basin entropy, by another already-scored structural feature, or by whether a form has any long cycle at all?

**No new PyPhi scoring.** The study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1483, md5 checked). Φ,
attractor count K and basin entropy H are the CSV columns; cycle lengths (P2, L3), F4 and F9 are recomputed from each spec by the deterministic
transition map. The environment carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi
calls) is kept as an environment check. Seed-131 completion is deferred. Work dir: /workspace/ergo-r18, single process (--jobs 2 limit respected).

## Data and design (fixed here)

- Triadic forms (Φ > 1e-6): seed 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780. L3 = number of cycles of length ≥ 3; P2 = cycles of
  length 2; K = attractor count; H = basin entropy (CSV); F9 = n_negative_mutual_pairs; PRES = 1[L3 ≥ 1].
- **Within F4:** F4 levels (integer round(8·F4)) with ≥ 100 forms in the four-seed pool; (seed, F4) cells with ≥ 30 forms (the #1483 design: 13
  levels; 11 / 13 / 13 / 11 cells for seeds 71 / 89 / 107 / 131).
- **Partial correlation, per seed:** in every cell, rank Φ, L3 and each control (average ranks), centre them, regress the centred ranks of Φ and
  of L3 on the centred ranks of the controls by least squares (cell-specific coefficients), and take the residuals. The seed's partial ρ is the
  Pearson correlation of the residuals pooled over that seed's cells. With no controls it is the #1483 statistic.
- **Models (controls):** M0 none; M1 K; M2 H; M3 K + H; M4 K + H + F9 (F9 is the other structural feature scored in every ergodicity round and the
  one #1469 tested); M5 K + H + P2 (is the long-cycle link beyond the length-2 cycles the same forms carry).
  Controls with no variation in a cell contribute nothing in that cell.
- **Bootstrap:** 2,000 within-cell resamples, numpy seed 11, one resample feeding every model and every seed (paired); per-seed 95% percentile
  intervals; SE = bootstrap SD.
- **Meta-analysis across the four seeds:** fixed effects, weights 1/SE², CI = estimate ± 1.959964·SE_meta, Cochran Q (df 3).
  Reported for each model: meta partial ρ_M; retention ratio r_M = meta ρ_M / meta ρ_0; and the drop Δ_M = ρ_0 − ρ_M (paired per seed, SE from the
  paired bootstrap, meta-analyzed the same way).

## Call rules (fixed here)

- **Per model M1–M5:** ABSORBED if the meta lower bound ≤ 0; RETAINED if the lower bound > 0 and r_M ≥ 0.5; REDUCED if the lower bound > 0 and
  r_M < 0.5.
- **Drop test per model:** SHRINKS if the meta interval for Δ_M has lower bound > 0; NO_SHRINK otherwise.
- **Presence check (PRES):** meta ρ(Φ, PRES) within F4 computed the same way. PRESENCE_DRIVEN if meta ρ(Φ, PRES) ≥ 0.9 · meta ρ(Φ, L3);
  COUNT_MATTERS if ≤ 0.7 · meta ρ(Φ, L3); MIXED otherwise.
- **Heterogeneity:** Cochran Q p ≥ 0.05 is HOMOGENEOUS, otherwise HETEROGENEOUS (reported for M0 and M3).

## Hypotheses

- **H1:** M1 (control K) is REDUCED or ABSORBED (r < 0.5).
- **H2:** M2 (control H) is RETAINED.
- **H3:** M3 (K + H) is REDUCED or ABSORBED.
- **H4:** M3 is not ABSORBED (meta lower bound > 0).
- **H5:** |meta ρ_M4 − meta ρ_M3| < 0.01 (F9 adds nothing).
- **H6:** M3's seeds are HOMOGENEOUS.
- **H7:** PRES check is PRESENCE_DRIVEN.
- **H8:** Δ_K (M1) is SHRINKS.

## Predictions (written before the run)

| Item | Predicted meta | Predicted call |
|---|---|---|
| M0 (control) | +0.0732 [+0.0431, +0.1033] | reproduces #1483 |
| M1 (K) | +0.03 [+0.00, +0.06] | REDUCED |
| M2 (H) | +0.06 | RETAINED |
| M3 (K + H) | +0.025 | REDUCED |
| M4 (K + H + F9) | within 0.01 of M3 | — |
| M5 (K + H + P2) | +0.025 | REDUCED |
| PRES | about 0.9 of ρ(Φ, L3) | PRESENCE_DRIVEN |

## Controls (fixed here)

Gate; CSV counts (877 / 2,110 / 1,800 / 993); attractor count and basin entropy recomputed from spec equal the CSV; P2 + L3 = C1;
no duplicate specs; #1483's per-seed within-F4 ρ(Φ, L3) reproduced as M0 (71 +0.1070, 89 +0.0559, 107 +0.0833, 131 +0.0617) and its meta
(+0.0732). Note on interpretation: K counts attractors including the long cycles, so a control for K removes part of L3 mechanically; the calls
describe how much of the link is shared with K, not a causal path.

## Not done

No new stream, no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output.
