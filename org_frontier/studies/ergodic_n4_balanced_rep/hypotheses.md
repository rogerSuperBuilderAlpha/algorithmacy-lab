# ergodic_n4_balanced_rep — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_balanced` (PR #1453) drew a balanced four-node sample. Its fresh set (100 dyadic + 100
triadic, seed 71) gave `SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)` on both basin entropy and attractor count.
Its pooled set (201 + 201) gave `SPLIT_ONLY_N4 (DECISIVE)` on both, but reused the 101 dyadic forms of
seeds 23/37/53. This study is a fully independent replication at twice the fresh size: 200 dyadic + 200
triadic forms from a new seed (89), reusing nothing from seeds 23, 37, 53 or 71.

## Family and measures (identical to #1432, #1442, #1450, #1453)

Four nodes; node j reads the other three in index order (no self-input); rule = 3-input truth table
(0..255). Whole-form Φ = `classify_rules(rules, labels=("W","S","C","D")).max_phi` (exact PyPhi
b78d0e342, IIT 4.0). Attractors and basin entropy (bits) from `_boolean_ergo` on the 16-state
synchronous map. Triadic = Φ > 1e-6; dyadic = Φ ≤ 1e-6.

## Exact sampling rule (fixed before any code)

1. **Seed-89 stream.** `rng = random.Random(89)`; each spec is a tuple of 4 draws of `rng.randrange(256)`,
   in order. A spec present in seeds 23, 37, 53 (#1450 CSVs) or in the seed-71 stream (#1453
   `seed71_stream.csv`), or earlier in the seed-89 stream, is skipped (not scored, not counted).
2. Every non-skipped spec is scored in stream order. The stream stops at the **200th dyadic** form; all
   scored specs up to and including it go to `results/seed89_stream.csv` with their stream index.
3. **Replication set (the only set hypotheses are tested on, 400 forms):** the first 200 dyadic and the
   first 200 triadic specs of the seed-89 stream.
4. Earlier CSVs are used only to exclude overlap, for controls, and for a clearly labeled descriptive
   combined view (below). No forms are dropped or replaced after scoring.

## Statistics (same as #1453)

- ρ = Spearman. Permutation p: 2,000 permutations of the first variable (numpy seed 7), one-sided,
  p = (1 + #null ≥ obs) / 2,001.
- For measure M (basin entropy or attractor count): D_M = ρ(indicator, M) − 0.80 × ρ(Φ, M).
- Bootstrap: 2,000 stratified resamples (with replacement within the dyadic group and within the triadic
  group, group sizes fixed; numpy seed 11). Percentile 95% interval for D_M.

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000.
- Spot recompute from scratch: the first dyadic and first triadic row of the seed-89 stream, plus seed-71
  stream rows 0 and the first seed-71 dyadic row, must match their CSV rows exactly.
- #1453 fresh 200 reproduced from `seed71_stream.csv`: ρ(Φ, entropy) 0.2190, ρ(indicator, entropy) 0.1996,
  D_entropy +0.0244, interval [−0.0316, +0.0782]; ρ(Φ, count) 0.3138, ρ(indicator, count) 0.3007,
  D_count +0.0497, interval [−0.0068, +0.1022].
- Independence check: no seed-89 spec appears in seeds 23/37/53/71; replication set is exactly 200 + 200
  with no duplicates.

## Hypotheses (replication set, 200 dyadic + 200 triadic, seed 89)

- **H1.** ρ(Φ, basin entropy) ≥ 0.20, permutation p < 0.05.
- **H2.** ρ(Φ, attractor count) ≥ 0.20, permutation p < 0.05.
- **H3.** D_entropy ≥ 0 (split-only on entropy).
- **H4.** D_count ≥ 0 (split-only on count).
- **H5.** The 95% interval for D_entropy excludes 0.
- **H6.** The 95% interval for D_count excludes 0.
- **H7.** Among the 200 triadic forms, ρ(Φ, entropy) ≥ 0.20, p < 0.05 (ladder inside triadic).
- **H8.** Among the 200 triadic forms, ρ(Φ, count) ≥ 0.20, p < 0.05.
- **H9 (full replication of #1453's pooled call).** Both measures come back `SPLIT_ONLY_N4 (DECISIVE)`
  with D > 0 (i.e. H3–H6 hold and H7, H8 fail).

## Verdict rule (replication set; one call per measure, same as #1453)

For M in {entropy, count}: `LADDER_N4` if the triadic-only test holds (H7 / H8); else `SPLIT_ONLY_N4` if
D_M ≥ 0; else `WEAK_LADDER_N4`. Append `(DECISIVE)` if the interval for D_M excludes 0, else
`(MARGIN_UNRESOLVED)`. Link: `N4_LINK_CONFIRMED` if H1 and H2 hold, `N4_LINK_PARTIAL` if one,
`N4_LINK_FAILS` if neither.

## Descriptive only (no hypotheses)

Same statistics on: fresh-71 (#1453's 100 + 100), fresh-89 (this study's 200 + 200), and the combined
independent fresh set (fresh-71 + fresh-89, 300 + 300; stratified bootstrap within group).

## Prediction

H1 holds, H2 holds, H3 holds, H4 holds, H5 fails, H6 holds, H7 fails, H8 fails, H9 fails.
Predicted calls: entropy `SPLIT_ONLY_N4 (MARGIN_UNRESOLVED)`; count `SPLIT_ONLY_N4 (DECISIVE)`.
