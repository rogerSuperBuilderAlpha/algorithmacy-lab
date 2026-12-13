# ergodic_n4_length3_seed89 — pre-registered hypotheses

Written and committed before any script for this study exists.

## Why

#1479 found that seed 89's within-F4 ρ(Φ, cycles) is +0.0229 against +0.0865 (seed 71) and +0.0615 (seed 107), a gap of +0.0511
(permutation p = 0.067). Most of that gap sat in cycles of length ≥ 3 (+0.0392) rather than length 2 (+0.0191), but the pre-registered
cycle-length rule called it UNCLEAR. This study tests, with all four seeds, (i) whether seed 89's link for cycles of length ≥ 3 is lower than
the other seeds' beyond chance, and (ii) whether the length-2 versus length-≥3 split replicates across the four seeds.

**No new PyPhi scoring.** The study reads only the committed CSVs of seeds 71, 89, 107 and 131 (copied unchanged from #1479, md5 checked).
Φ comes from those files; attractors, cycle lengths, F4 are recomputed from each spec by the deterministic transition map. The environment
carries exact IIT 4.0 PyPhi pinned at b78d0e342 and the **stub graphillion (disclosed)**; the gate (two PyPhi calls, memoryless Φ = 2,
sticky Φ = 0) is kept as an environment check. Work dir: /workspace/ergo-r17 (`--jobs` not needed; single process).

## Data and definitions (fixed here)

- Triadic forms (Φ > 1e-6): seed 71 (877), 89 (2,110), 107 (1,800), 131 (993) = 5,780.
- Cycles C1 = attractors of length ≥ 2; **P2** = number of cycles of length exactly 2; **L3** = number of cycles of length ≥ 3; C1 = P2 + L3.
- F4 = net sensitivity (integer round(8·F4)). **F4 levels with ≥ 100 forms in the four-seed pool; (seed, F4) cells with ≥ 30 forms** (the #1479
  part-3 rule). Within-F4 statistic for seed s and outcome Y: pooled within-cell ρ(Φ, Y) (Pearson correlation of within-cell centred ranks).
  Notation: ρ_Y,s.
- **"Others"** = the cells of seeds 71, 107 and 131 pooled. Gap D_Y = ρ_Y,others − ρ_Y,89 (positive = seed 89 lower).
- Bootstrap: 2,000 within-cell resamples, numpy seed 11, percentile 95%, with one resample feeding all outcomes (paired).
- Permutation: 2,000 permutations of seed labels over the pooled four-seed triadic forms keeping the four seed sizes (numpy seed 11);
  F4 levels fixed from the pool, cells re-formed per permutation; one-sided p = (1 + #{D_perm ≥ D_obs}) / 2001.

## Tests and call rules (fixed here)

- **T1 (L3 gap):** D_L3 with bootstrap interval and permutation p. DIFFERS if p < 0.05; NOT_DETECTED otherwise.
- **T2 (P2 gap):** the same for P2.
- **T0 (reference, C1):** the same for C1 with the four-seed pool (no call counted in the tally).
- **T3 (is the deficit specific to L3?):** E = D_L3 − D_P2, bootstrap interval and permutation p (same one-sided rule). SPECIFIC if p < 0.05;
  NOT_SPECIFIC otherwise.
- **T4 (heterogeneity across the four seeds):** Cochran Q on ρ_L3,s with weights 1/SE², SE = bootstrap SD, df 3. HETEROGENEOUS if p < 0.05;
  HOMOGENEOUS otherwise. Same for P2 (reported, no call counted).
- **T5 (does the split replicate across seeds?):** S_s = ρ_L3,s − ρ_P2,s per seed with paired bootstrap intervals; fixed-effects meta S with
  weights 1/SE², CI = S ± 1.959964·SE_meta; Cochran Q on S, df 3. REPLICATES if S_s > 0 for all four seeds, the meta lower bound > 0 and
  Q p ≥ 0.05; PARTIAL if the meta lower bound > 0 but some S_s ≤ 0 or Q p < 0.05; NOT otherwise.
- **T6 (L3 link overall):** fixed-effects meta of ρ_L3,s across the four seeds; POSITIVE if the lower bound > 0.

## Hypotheses

- **H1:** T1 is NOT_DETECTED (p ≥ 0.05).
- **H2:** T2 is NOT_DETECTED (p ≥ 0.05).
- **H3:** D_L3 > D_P2 (point estimates; seed 89's deficit is larger for L3 than for P2).
- **H4:** T3 is NOT_SPECIFIC.
- **H5:** T4 for L3 is HOMOGENEOUS.
- **H6:** T5 is REPLICATES.
- **H7:** T6 is POSITIVE.

## Predictions (written before the run)

| Item | Predicted | Predicted call |
|---|---|---|
| D_L3 | +0.045, bootstrap [0.00, 0.09], permutation p about 0.08 | NOT_DETECTED |
| D_P2 | +0.02, p about 0.25 | NOT_DETECTED |
| E = D_L3 − D_P2 | +0.025, p about 0.25 | NOT_SPECIFIC |
| Q p for L3 | about 0.2 | HOMOGENEOUS |
| S per seed | about +0.10 to +0.15 (every seed positive) | REPLICATES, if Q p ≥ 0.05 |
| meta ρ_L3 | about +0.07 [+0.04, +0.10] | POSITIVE |

## Controls (fixed here)

Gate; CSV md5/counts (triadic 877 / 2,110 / 1,800 / 993); attractor count and basin entropy recomputed from spec equal the CSV and
P2 + L3 = C1 for all 5,780; no duplicate specs across the seeds; #1479 per-seed within-F4 ρ(Φ, cycles) reproduced with the four-seed rule
(71 +0.0865, 89 +0.0229, 107 +0.0616, 131 +0.1148).

## Not done

No new stream, no catalog.json, MAP.md or root README change; no wall-clock timing in the CI-checked output.
