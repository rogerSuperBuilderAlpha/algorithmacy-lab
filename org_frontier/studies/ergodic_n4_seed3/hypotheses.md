# ergodic_n4_seed3 — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_seed2` (PR #1442, seed 37, pooled with #1432's seed 23 for 800 four-node forms) gave
`N4_LINK_PARTIAL / SPLIT_ONLY_N4`. The carrier call rested on H7, which held by 0.0027:
ρ(triadic yes/no, basin entropy) = 0.1400 against 0.80 × ρ(Φ, basin entropy) = 0.1373. This study
draws a third independent sample of 400 forms (seed 53) and pools it with seeds 23 and 37
(1,200 forms) to settle H7 and to say whether the margin is real or noise.

## Family and measures

Identical to #1432 and #1442: four nodes, each reads the other three in index order (no self-input),
rule a 3-input truth table (0..255). **New sample:** 400 specs from `random.Random(53)`, each spec a
tuple of 4 draws of `randrange(256)`. Whole-form Φ = `classify_rules(rules, labels=("W","S","C","D")).max_phi`
(exact PyPhi b78d0e342, IIT 4.0); attractors and basin entropy (bits) from `_boolean_ergo` on the
16-state synchronous map. Triadic = Φ > 1e-6. Permutation p: 2,000 permutations of Φ
(numpy seed 7), one-sided, p = (1 + #null ≥ obs) / 2,001. Duplicate specs across samples are kept once.

Inputs copied unchanged: `results/seed23_forms.csv` = #1432 `ergodic_n4_ladder/results/forms.csv`;
`results/seed37_forms.csv` = #1442 `ergodic_n4_seed2/results/forms.csv`.

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2, sticky dyadic Φ = 0.
- Spot recompute: one row from each of seeds 23, 37 and 53 recomputed from scratch matches its CSV row.
- Seed 23 alone (#1432): 400 forms; ρ(Φ, entropy) 0.2032, ρ(Φ, count) 0.2258, triadic-only ρ(Φ, entropy) 0.1854.
- Seed 37 alone (#1442): 400 forms, 364 triadic; ρ(Φ, entropy) 0.1442 (p 0.0035), ρ(Φ, count) 0.2113
  (p 0.0005), triadic-only 0.0665 (p 0.1044), ρ(indicator, entropy) 0.1782.
- Pooled 23 + 37 (#1442): 800 forms, 730 triadic; ρ(Φ, entropy) 0.1717 (p 0.0005), ρ(Φ, count) 0.2175
  (p 0.0005), triadic-only 0.1237 (p 0.0010), ρ(indicator, entropy) 0.1400.

## Hypotheses (new sample, seed 53 alone)

- **H1.** ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H2.** ρ(Φ, attractor count) ≥ 0.20, permutation p < 0.05.
- **H3.** Among triadic forms only, ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.

## Hypotheses (pooled, seeds 23 + 37 + 53, ~1,200 forms)

- **H4.** ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H5.** ρ(Φ, attractor count) ≥ 0.20, permutation p < 0.05.
- **H6.** Triadic-only ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H7.** ρ(1[Φ > 0], basin entropy) ≥ 0.80 × ρ(Φ, basin entropy) (same split-only test as #1442).
- **H8 (is H7 decisive?).** Margin D = ρ(indicator, entropy) − 0.80 × ρ(Φ, entropy). Bootstrap: 2,000
  resamples of the pooled forms with replacement (numpy seed 11), percentile 95% interval for D.
  H8 holds if the interval excludes 0.
- **H9 (does the indicator beat Φ outright?).** ρ(indicator, entropy) ≥ ρ(Φ, entropy) on the pool.

## Verdict rule (pooled)

- Link: `N4_LINK_CONFIRMED` if H4 and H5 hold; `N4_LINK_PARTIAL` if one holds; `N4_LINK_FAILS` if neither.
- Carrier: `LADDER_N4` if H6 holds; else `SPLIT_ONLY_N4` if H7 holds; else `WEAK_LADDER_N4`.
- Decisiveness: append `(DECISIVE)` if H8 holds, `(MARGIN_UNRESOLVED)` if it fails. A carrier call
  with `MARGIN_UNRESOLVED` means 1,200 forms cannot separate split-only from weak ladder at the 0.80 ratio.

## Prediction

H1 fails, H2 holds, H3 fails. Pooled: H4 fails, H5 holds, H6 fails, H7 holds narrowly, H8 fails
(the interval straddles 0), H9 fails. Verdict `N4_LINK_PARTIAL / SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`.
