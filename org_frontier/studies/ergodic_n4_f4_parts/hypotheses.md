# ergodic_n4_f4_parts — pre-registered hypotheses

Written and committed before any script for this study exists.

## Question

`ergodic_n4_phi_fixed_masks` (PR #1469) found that F4 (net sensitivity) alone masks Φ's link to fixed points: on the
2,629 forms of the 27 (F4, F9) cells the pooled within-F4-stratum ρ(Φ, fixed points) is +0.0877 [+0.0462, +0.1292]
against +0.0406 [+0.0015, +0.0783] with no strata (paired +0.0471 [+0.0209, +0.0745]). F4 is the sum over the four
nodes of each node's sensitivity. This study splits F4 into its natural parts and asks which part, used as the sole
stratifier, reproduces the masking. Secondary: F4-alone against the joint (F4, F9) cells for attractor count, cycles
and mean cycle length.

## Data (no PyPhi scoring planned)

The same 2,987 triadic forms (877 from `seed71_stream.csv`, 2,110 from `seed89_stream.csv`, copied unchanged from
#1469). Φ is the exact PyPhi value in the CSV; fixed points F6, attractor count K, cycles C1, mean cycle length C3
computed from the spec as in #1463–#1469.

## Components of F4 (fixed here)

For node j with truth table f on its three inputs, node sensitivity s_j = (number of pairs (x, i) with
f(x) ≠ f(x ⊕ e_i), x over 8 input patterns, i over 3 inputs) / 8, a multiple of 1/8 between 0 and 3. I use
the integer 8·s_j. Then F4 = Σ_j s_j (checked as a control). Sort the four 8·s_j in descending order:
v1 ≥ v2 ≥ v3 ≥ v4. An input i of node j is **essential** if flipping it ever changes f.

- **A1 max node sensitivity** = v1.
- **A2 min node sensitivity** = v4.
- **A3 number of sensitive nodes** = number of nodes with s_j > 1.5 (8·s_j > 12; 1.5 is the mean sensitivity of a random
  3-input rule).
- **A4 second-largest node sensitivity** = v2.
- **A5 third-largest node sensitivity** = v3.
- **A6 sensitivity range** = v1 − v4.
- **A7 number of essential edges** = number of essential (node, input) pairs, 0 to 12.
- **A9 full sorted sensitivity vector** (v1, v2, v3, v4): the finest partition of which F4 is a coarsening;
  coverage-limited (see below).

## Common set and the ≥ 30 rule (fixed here)

- **Common set** = the 2,629 forms of the 27 (F4, F9) cells with ≥ 30 forms (#1467–#1469).
- For each component X, strata are the exact levels of X that have **≥ 30 forms of the common set**; forms in other
  levels are not used for X. Everything for X is computed on **X's covered forms**: the no-strata ρ, the F4-alone ρ
  (F4 levels as in #1469, no further size rule) and the X-strata ρ, so every difference is paired and on the same forms.
- I counted forms per level, not outcomes, before fixing this. Common-set coverage: A1 5 of 6 levels / 2,627 forms;
  A2 5 of 5 / 2,629; A3 5 of 5 / 2,629; A4 5 of 6 / 2,622; A5 5 of 6 / 2,613; A6 6 of 10 / 2,564; A7 4 of 6 / 2,623;
  A9 25 of 190 cells / 1,168 forms. F4 has 13 levels, all covering the 2,629 forms. The A-components have only 4 to 6
  strata, so they hold F4's information fixed more coarsely by construction; A9 is the only one finer than F4.

## Statistics

- ρ = Spearman. **Pooled within-stratum ρ** = Pearson correlation, over all forms of all used strata, of the within-stratum
  centred ranks (ties averaged). Same as #1466–#1469.
- **Uncertainty.** 2,000 simple bootstrap resamples of the covered forms (numpy seed 11) with the original strata
  labels; one resample is shared by every statistic of that set, so differences are paired; percentile 95% intervals.
- **Sign consistency:** among strata with a defined ρ_s, the share with ρ_s > 0. **Heterogeneity:** Cochran's Q on
  Fisher z of the ρ_s, weights (n_s − 3)/1.06, χ² p with (k − 1) degrees of freedom.
- **Gain ratio** for a component = (ρ_X − ρ_none) / (ρ_F4 − ρ_none) on the same forms (descriptive).
- **Call per component:** `EXCEEDS_F4` if X − F4 has lower bound > 0; else `REPRODUCES` if X − none has lower bound > 0 and
  the X − F4 interval includes 0; `PARTIAL` if X − none has lower bound > 0 and X − F4 has upper bound < 0;
  `NOT_MASKING` if the X − none interval includes 0 or lies below it. (With these sample sizes "includes 0" is a weak
  criterion for reproducing F4; the gain ratio and intervals are reported next to it.)
- **Best component** = the component (A1–A7) with the highest pooled ρ.

## Secondary: F4-alone vs joint cells for K, C1, C3

For each target T in {K attractor count, C1 cycles, C3 mean cycle length}: the pooled within-stratum ρ(Φ, T) with
F4-only strata and with the 27 joint (F4, F9) cells, and their paired difference (joint − F4-alone), on the same forms.
For K and C1: the 2,629 forms of the common set. For C3: the cycle-bearing forms of the common set that lie in an F4
level with ≥ 30 cycle-bearing forms and in a joint cell with ≥ 30 cycle-bearing forms (the same forms for both
schemes).

## Controls (must reproduce exactly, else the run stops)

- Gate: memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000. Spot recompute (PyPhi): first triadic row of
  each stream (2 rows).
- 877 + 2,110 = 2,987 forms, no duplicates; attractor count and basin entropy recomputed from the spec equal the CSV;
  attractor count − cycles = fixed points for all; Σ_j 8·s_j = 8·F4 for all forms.
- Unstratified ρ(Φ, F6) over all forms +0.0282; #1469 reproduced on the common set: 2,629 forms, none +0.0406,
  F4-alone +0.0877, joint +0.0853; and #1467's joint-cell ρ(Φ, K) +0.1070, ρ(Φ, C1) +0.0389.

## Predicted values (nothing has been computed with any component)

| quantity (X's covered forms) | predicted point | predicted 95% interval |
|---|---|---|
| each of A2 and A5, pooled ρ(Φ, F6) | 0.07 | [0.03, 0.11] |
| each of A1, A3, A4 | 0.06 | [0.02, 0.10] |
| each of A6, A7 | 0.05 | [0.01, 0.09] |
| X − F4 for any A-component | −0.02 | [−0.06, +0.02] |
| A9 − F4 on A9's forms | 0.00 | [−0.04, +0.04] |
| joint − F4-alone, K | 0.00 | [−0.03, +0.03] |
| joint − F4-alone, C1 | 0.00 | [−0.03, +0.03] |
| joint − F4-alone, C3 | −0.01 | [−0.05, +0.03] |

Basis: F4 is the sum of the parts, so each part carries some of it; the coarse strata of the A-components should
recover somewhat less than F4's 13 levels. I have no earlier result on any component, so these are guesses.

## Hypotheses

- **H1.** At least one of A1–A7 has an X − none paired interval with lower bound > 0 (some component masks).
- **H2.** A2 (min node sensitivity) masks (X − none lower bound > 0).
- **H3.** A1 (max node sensitivity) masks. Predicted NOT to hold.
- **H4.** A7 (number of essential edges) masks. Predicted NOT to hold.
- **H5.** No component A1–A7 has X − F4 with lower bound > 0 (none exceeds F4).
- **H6.** The best component has pooled ρ(Φ, F6) ≥ 0.07.
- **H7.** The best component's X − F4 interval includes 0.
- **H8.** A9 − F4 (on A9's covered forms) has an interval that includes 0.
- **H9.** (secondary) joint − F4-alone for K has an interval that includes 0.
- **H10.** (secondary) joint − F4-alone for C1 includes 0.
- **H11.** (secondary) joint − F4-alone for C3 includes 0.

## Prediction

H1, H2, H5, H6, H7, H8, H9, H10, H11 true; H3 and H4 false. Calls: A2 and A5 `REPRODUCES` or `PARTIAL`, A1/A3/A4 `PARTIAL`
or `NOT_MASKING`, A6/A7 `NOT_MASKING`.
