# ergodic_n4_seed71_chance — pre-registered hypotheses

Written and committed before any script for this study exists. No null simulation, max-deviation statistic, multiplicity adjustment or
leave-one-seed-out statistic of this study has been computed on any data.
Before writing this I read only published numbers: #1494 (ρ(F4, F6) −0.1436 / −0.0457 / −0.0112; Cochran Q p 0.0193; permutation p 0.0155),
#1497 (G = others − seed 71 = +0.1141 [+0.0311, +0.1915]; permutation p 0.0055), #1499 (C1 explained share +1.0312 [+0.6377, +1.9652]; overall F6 = 0
share difference +0.0262 [−0.0123, +0.0645]), #1501 (Gap_hi +0.0842 [+0.0252, +0.1431]), #1482 (Δ_pooled +0.0393 [+0.0162, +0.0627]; Δ_seed-term
+0.0304 [+0.0062, +0.0543]; Δ per seed +0.0646 / +0.0470 / +0.0021) and #1479 (four-seed pooled (e) Δ +0.0405 [+0.0208, +0.0600]; meta +0.0587).

## Question

Three studies (#1497, #1499, #1501) found that seed 71 differs from seeds 89 and 107 in ρ(F4, F6) and in where its F6 = 0 forms sit, but no feature
explained it. **Is seed 71's F4–F6 difference plausibly what chance produces when one of three seeds is picked as the outlier after seeing the data?**
No node-level feature is used (ergodicity round 21 tests those).

## Data (no new scoring)

- Streams copied unchanged: seeds 71, 89 (#1469), 107 (#1471), 131 (#1477, partial). Exact IIT 4.0, PyPhi pinned at b78d0e342,
  `/workspace/obgs-venv/bin/python`; `graphillion` is an import stub (disclosed in FINDINGS.md).
- **Seed units** as in #1482–#1501: within each sample (OLD = seeds 71 + 89; FRESH = seed 107) the common set of (F4, F9) cells with ≥ 30 forms, split by seed,
  keeping F4 levels with ≥ 30 forms of that seed. Expected 671 / 1,840 / 1,566 forms. **Pool** = the three seed units together, 4,077 forms.
- Seed 131: its own common set by the same rule (expected 612 forms, as in #1494), descriptive only.
- **Outcome of interest:** b_s = ρ(F4, F6) (Spearman) on seed unit s.

## (a) Null simulation

- **How the seeds were generated:** each stream is `random.Random(seed)` drawing four tables uniformly from 0..255 per form, keeping triadic forms
  (Φ > 1e-6) until a target count (#1471, #1477 code). The streams were **not** stratified by F4. So the primary null does **not** stratify.
- **Primary null (unstratified):** the 4,077 pooled unit forms are randomly partitioned, without replacement, into three pseudo-seeds of 671, 1,840 and
  1,566 forms. This treats the unit membership as fixed and asks whether the seed labels are exchangeable.
- **Sensitivity null (stratified by F4 level):** within each F4 level of the pool, the level's forms are randomly partitioned into the three pseudo-seeds
  in the counts that the real seeds have at that level. This conditions on each seed's observed F4 mix. It is reported beside the primary, not used for calls.
- 10,000 partitions each, numpy `default_rng(11)`, primary first, then sensitivity.
- Approximation disclosed in advance: the unit rule (cells and levels with ≥ 30 forms) is applied once to the real seeds and not re-applied inside each
  partition, and the pool is treated as the population of forms.

## (b) Max-deviation statistic

For a partition with pseudo-seed correlations b_1, b_2, b_3 (sizes 671, 1,840, 1,566):
- deviation of pseudo-seed s: δ_s = b_{rest(s)} − b_s, where b_{rest(s)} is ρ(F4, F6) on the other two pseudo-seeds pooled (as "others" in #1497);
- **T = max_s |δ_s|.**
- Observed: δ_71 = G = others − seed 71, T_obs = max over the three real seeds of |δ_s|. If seed 71 is not the most extreme real seed, that is reported.
- **p_max = (1 + #{T_sim ≥ T_obs}) / (10,000 + 1)**, separately for the primary and the sensitivity null.
- Also reported, not used for calls: the uncorrected probability for a pseudo-seed of seed 71's size, (1 + #{|δ_1| ≥ |δ_71|}) / 10,001; and seed 131's
  deviation from the pool of seeds 71, 89 and 107, descriptive.
- Call: **CHANCE_PLAUSIBLE** if the primary p_max ≥ 0.05; **NOT_CHANCE** if p_max < 0.05.

## (c) Multiplicity note

List the seed-71-related tests run in #1494, #1497, #1499 and #1501. Headline test per study (fixed here):
- #1494: permutation of the seed label within F4 level, p = 0.0155 (Cochran Q p = 0.0193 listed too).
- #1497: permutation of the seed-71 / others label within F4 level, p = 0.0055.
- #1499: the gap G (same quantity as #1497) and the C1 counterfactual; neither reports a p-value.
- #1501: Gap_hi = +0.0842 [+0.0252, +0.1431]; no p-value reported.
Where a study reports no p-value, a two-sided bootstrap p-value is computed from its headline interval statistic as p = 2·min(share of bootstrap
replicates ≤ 0, share ≥ 0), with the bootstrap of that study (2,000 resamples within seed units, `default_rng(11)`), and disclosed as computed here.
For #1499 the headline is the C1 explained share. Holm adjustment is applied to the four headline p-values (one per study), and separately to all
listed p-values. Because #1497 and #1499 share G, the note also reports the adjustment with #1499 dropped.

## (d) Leave-one-seed-out on the pooled results

- **#1482:** Δ_pooled (sample term) +0.0393 and Δ_seed-term +0.0304. Recompute each with seed 71 left out, with seed 89 left out, and with seed 107 left out.
  For the sample-term variant, the common sets are rebuilt within each remaining sample as in #1482; if OLD keeps only seed 89, OLD's common set is rebuilt on seed 89 alone.
  For the seed-term variant the (seed, F4 level) groups of the remaining seeds are kept as in #1482.
- **#1479:** four-seed pool (seeds 71, 89, 107, 131), common set of (F4, F9) cells with ≥ 30 forms over the pool, F4 levels with ≥ 30, (e) Δ = F4-alone − none,
  +0.0405. Recompute leaving out each of the four seeds, rebuilding the common set on the remaining pool.
- Bootstrap: 2,000 resamples, `default_rng(11)`, percentile 95%. Call MASKING if the lower bound > 0, as in #1482.
- **Seed 71 DRIVES** a pooled result if leaving seed 71 out makes it not MASKING while the full result is MASKING; otherwise **NOT_DRIVEN**.

## Hypotheses

- **H1.** The primary max-deviation p_max is < 0.05 (NOT_CHANCE).
- **H2.** Seed 71 is the most extreme of the three real seeds (|δ_71| = T_obs).
- **H3.** The sensitivity (F4-stratified) p_max is < 0.05.
- **H4.** The primary and sensitivity p_max differ by less than 0.02.
- **H5.** All four headline p-values stay < 0.05 after Holm adjustment.
- **H6.** #1482 Δ_seed-term stays MASKING with seed 71 left out.
- **H7.** #1482 Δ_pooled (sample term) stays MASKING with seed 71 left out.
- **H8.** #1479 four-seed (e) Δ stays MASKING (lower bound > 0) with seed 71 left out.

My prediction: H2, H6, H7, H8 true; H1, H3, H4, H5 uncertain. I lean toward NOT_CHANCE but expect the max-deviation correction to raise p well above 0.0055.
