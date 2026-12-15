# ergodic_n4_balanced — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_seed3` (PR #1450) pooled 1,200 random four-node forms (seeds 23, 37, 53) and got
`N4_LINK_PARTIAL / WEAK_LADDER_N4 (MARGIN_UNRESOLVED)`. The split-only test compares
ρ(triadic yes/no, basin entropy) with 0.80 × ρ(Φ, basin entropy). Its margin D was −0.0119 with a 95%
bootstrap interval of [−0.0687, +0.0384]. The cause: only 101 of 1,200 random forms were dyadic, so the
yes/no variable carried little information and swung by seed (0.1016, 0.1782, 0.0633).

This study removes the imbalance. It draws equal numbers of triadic and dyadic four-node forms from the
same random family and runs the split-only test on basin entropy **and** on attractor count.

## Family and measures (identical to #1432, #1442, #1450)

Four nodes; node j reads the other three in index order (no self-input); rule = 3-input truth table
(0..255). Whole-form Φ = `classify_rules(rules, labels=("W","S","C","D")).max_phi` (exact PyPhi
b78d0e342, IIT 4.0). Attractors and basin entropy (bits) from `_boolean_ergo` on the 16-state
synchronous map. Triadic = Φ > 1e-6; dyadic = Φ ≤ 1e-6.

## Exact sampling rule (fixed before any code)

1. **Seed-71 stream.** `rng = random.Random(71)`; each spec is a tuple of 4 draws of `rng.randrange(256)`,
   drawn in order (same generator as #1432/#1442/#1450, new seed). A spec already present in seeds 23,
   37 or 53, or earlier in the seed-71 stream, is skipped (not scored, not counted).
2. Every non-skipped spec is scored in stream order. The stream stops at the spec that is the **100th
   dyadic** form; every scored spec up to and including it is written to `results/seed71_stream.csv`
   (with its stream index).
3. **Fresh balanced set (primary, 200 forms):** the first 100 dyadic and the first 100 triadic specs of
   the seed-71 stream.
4. **Pooled balanced set (secondary, 402 forms):** all 201 dyadic forms (the 101 dyadic forms of seeds
   23/37/53 from #1450, copied unchanged, plus the 100 fresh seed-71 dyadic forms) and the first **201**
   triadic specs of the seed-71 stream.
5. Seed 71's full stream (all scored forms, unbalanced) is reported only as a descriptive fourth random
   seed; no hypothesis depends on it.

No forms are dropped or replaced after scoring.

## Statistics

- ρ = Spearman. Permutation p: 2,000 permutations of the first variable (numpy seed 7), one-sided,
  p = (1 + #null ≥ obs) / 2,001.
- Margin for measure M (M = basin entropy or attractor count): D_M = ρ(indicator, M) − 0.80 × ρ(Φ, M).
- Bootstrap: 2,000 **stratified** resamples (resample with replacement within the dyadic group and within
  the triadic group, keeping both group sizes fixed; numpy seed 11). Percentile 95% interval for D_M.

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000.
- Spot recompute from scratch: one row from each of seeds 23, 37, 53 (rows 0, 100, 200, as in #1450)
  plus the first dyadic and the first triadic row of the seed-71 stream must match their CSV rows exactly.
- #1450 pooled 1,200 (seeds 23 + 37 + 53, duplicates kept once): 1,099 triadic / 101 dyadic;
  ρ(Φ, entropy) 0.1593, ρ(Φ, count) 0.2163, triadic-only ρ(Φ, entropy) 0.1235, ρ(indicator, entropy) 0.1155.
- Sampling check: the fresh set has exactly 100 + 100 forms, the pooled set exactly 201 + 201, with no
  duplicate specs.

## Hypotheses (fresh balanced set, 100 dyadic + 100 triadic)

- **H1.** ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H2.** ρ(Φ, attractor count) ≥ 0.20, permutation p < 0.05.
- **H3 (split-only, entropy).** ρ(indicator, entropy) ≥ 0.80 × ρ(Φ, entropy), i.e. D_entropy ≥ 0.
- **H4 (split-only, count).** ρ(indicator, count) ≥ 0.80 × ρ(Φ, count), i.e. D_count ≥ 0.
- **H5 (decisive, entropy).** The 95% stratified bootstrap interval for D_entropy excludes 0.
- **H6 (decisive, count).** The 95% stratified bootstrap interval for D_count excludes 0.
- **H7 (ladder inside triadic, entropy).** Among the 100 triadic forms, ρ(Φ, entropy) ≥ 0.20, p < 0.05.
- **H8 (ladder inside triadic, count).** Among the 100 triadic forms, ρ(Φ, count) ≥ 0.20, p < 0.05.

## Hypothesis (pooled balanced set, 201 + 201)

- **H9 (replication).** The pooled set gives the same carrier call as the fresh set on both measures
  (same sign of D_entropy and of D_count, and same LADDER call by the H7/H8 rule).

## Verdict rule (fresh set; one call per measure)

For M in {entropy, count}:
- `LADDER_N4` if the triadic-only test (H7 for entropy, H8 for count) holds;
- else `SPLIT_ONLY_N4` if D_M ≥ 0; else `WEAK_LADDER_N4`;
- append `(DECISIVE)` if the bootstrap interval for D_M excludes 0, else `(MARGIN_UNRESOLVED)`.

Link call (as before, on the fresh set): `N4_LINK_CONFIRMED` if H1 and H2 hold, `N4_LINK_PARTIAL` if one
holds, `N4_LINK_FAILS` if neither. Note: balancing the groups changes the population, so these
correlations are not estimates for random forms; they answer only whether the yes/no split carries the
link once both groups are equally represented.

## Prediction

H1 holds, H2 holds, H3 holds, H4 holds, H5 holds, H6 fails, H7 fails, H8 fails, H9 holds.
Predicted calls: entropy `SPLIT_ONLY_N4 (DECISIVE)`; count `SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`.
