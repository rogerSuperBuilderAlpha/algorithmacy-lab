# ergodic_n4_f4_level_heterogeneity — findings

**Status: RUN.** Why does Φ's link to fixed points (F6) differ between levels of F4 (net sensitivity, the sum of the node
sensitivities)? Pre-registered in [`hypotheses.md`](hypotheses.md) (commit `2baef2b7`, before any code). No new scoring: the
three streams are copied unchanged from #1469 (seeds 71, 89) and #1471 (seed 107).

**Answer: the spread between levels is what sampling noise alone produces, and none of the five candidate explanations (nor the F4 level itself) separates the levels.**

## Units and controls (all PASS, `results/analyze_output.txt`)

- A unit is (sample, F4 level) with ≥ 30 forms of that sample's common set of (F4, F9) cells with ≥ 30 forms. **25 units, 4,195 forms:**
  OLD (seeds 71+89) 13 units / 2,629 forms; FRESH (seed 107) 12 units / 1,566 forms. No unit had a constant Φ or F6.
- Controls: gate; 3/3 PyPhi spot recomputes; attractor count and basin entropy recomputed from spec equal the CSV for all 4,787 triadic
  forms; sorted node sensitivities sum to 8·F4 for all. **#1469 reproduced:** all 13 old levels match in size and ρ_u to 3 dp, none
  +0.0406, F4-alone +0.0877, Cochran Q 13.5235 on 12 df, p 0.3322. **#1471 reproduced:** 1,566 forms, 12 levels, none +0.0701,
  F4-alone +0.0722.

## How big is the spread, and is it more than chance?

| set | units | ρ_u range | Cochran Q (df) | p | I² | τ² (in z) |
|---|---|---|---|---|---|---|
| OLD | 13 | −0.0758 to +0.1811 | 13.5235 (12) | 0.3322 | 0.113 | 0.00070 |
| FRESH | 12 | −0.0429 to +0.2277 | 11.5800 (11) | 0.3960 | 0.050 | 0.00045 |
| **All** | 25 | | **25.2819 (24)** | **0.3906** | **0.051** | **0.00035** |

Permutation check (Φ shuffled within each unit, 2,000 times, numpy seed 11): the across-unit SD of ρ_u is 0.0844 against a shuffled
mean of 0.0997, p = 0.8056. The levels differ no more than levels would if Φ had no link in any of them. The estimated true spread
(τ ≈ 0.019 in z) is small next to the link itself (+0.07 to +0.09 pooled).

## Candidate explanations: level-by-level meta-regression (pooled slope per across-unit SD of the moderator, z ≈ ρ)

| id | moderator | predicted | pooled slope [95% bootstrap] | OLD | FRESH | weighted R² | call |
|---|---|---|---|---|---|---|---|
| M1 | SD of Φ in the level | + | +0.0242 [−0.0218, +0.0657] | +0.0028 | +0.0685 | 0.046 | NOT_SUPPORTED |
| M2 | share of forms with a cycle | − | −0.0009 [−0.0411, +0.0423] | −0.0085 | +0.0103 | 0.000 | NOT_SUPPORTED |
| M3 | share of forms with a negative two-way pair (F9) | + | +0.0128 [−0.0313, +0.0578] | +0.0341 | −0.0232 | 0.012 | NOT_SUPPORTED |
| M4 | mean third-largest node sensitivity | + | −0.0026 [−0.0448, +0.0396] | −0.0231 | +0.0330 | 0.001 | NOT_SUPPORTED |
| M5 | SD of F6 (range restriction on the outcome) | + | +0.0059 [−0.0364, +0.0469] | −0.0073 | +0.0265 | 0.003 | NOT_SUPPORTED |
| M6 | the F4 level itself | − | −0.0048 [−0.0465, +0.0387] | −0.0240 | +0.0269 | 0.002 | NOT_SUPPORTED |

Stratified bootstrap within units, 2,000 resamples, numpy seed 11, percentile 95%. No interval clears 0. The old and fresh slopes agree
in sign only for M1 (+0.0028 and +0.0685); for M2–M6 they point in opposite directions. Residual Q after each moderator stays at p 0.34–0.40
(nothing left to explain). Fresh − old weighted mean of z: **+0.0140 [−0.0489, +0.0779]** (the two samples sit at the same level).

**Secondary (seed-level units).** 38 units (seed 71: 11, seed 89: 14, seed 107: 13; 4,593 forms): Cochran Q 37.6833 on 37 df,
p 0.4378. All six moderators NOT_SUPPORTED (pooled slopes +0.0316, −0.0004, −0.0058, +0.0070, +0.0121, +0.0071; every interval spans 0).

## Hypothesis tally (call rules in `hypotheses.md`)

True: H1 (Q p 0.3906 ≥ 0.05), H2 (permutation p 0.8056), H9 (sample difference includes 0), H10 (no seed-level moderator clear of 0),
H11 (0 of M1–M5 SUPPORTED). False: H3–H8 (each moderator NOT_SUPPORTED). **5 of 11 true, and the prediction written in
`hypotheses.md` matched on 11 of 11** (the prediction was "mostly noise").

## Reading

- The link between Φ and fixed points inside an F4 level ran from −0.076 to +0.181 in the old forms and from −0.043 to +0.228 in
  fresh forms. Levels with few forms and a weak link, and levels with a strong one, show up at random in both samples.
- The #1469 masking result (F4 held fixed raises the link) and its absence in #1471 are not explained by a level-level mix of cycles,
  F9, third-largest sensitivity or range. The samples differ by +0.014 in the average within-level link, which is nothing.
- This does **not** prove the levels are identical: with 25 units the bootstrap slopes have intervals of roughly ±0.04 to ±0.07 per SD, so
  moderator effects of that size cannot be excluded, and the true spread (τ ≈ 0.019) is small but not exactly zero.

## Caveats

Two samples, one four-node 3-input family. M2, M3, M4 and M6 all move with F4 along the level axis, so they cannot be separated from each other
with these units (no joint model fitted, as pre-registered). The permutation check's null has ρ = 0 in every unit, so it is slightly generous
to calling heterogeneity; it still gave p 0.81. Cochran Q uses the 1.06 Spearman variance factor of #1469, an approximation.

PyPhi: exact IIT 4.0, pinned at commit b78d0e342, run with /workspace/obgs-venv/bin/python. **Disclosure:** the environment uses a stub `graphillion` module (PyPhi imports it but the code paths used here never call it); it does not affect any Φ value. The gate (memoryless Φ = 2, sticky Φ = 0) and spot recomputes pass.
