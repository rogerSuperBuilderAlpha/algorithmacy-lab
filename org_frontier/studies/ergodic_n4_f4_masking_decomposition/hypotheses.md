# ergodic_n4_f4_masking_decomposition — pre-registered hypotheses

Written and committed before any script for this study exists. No decomposition statistic has been computed on any data. Before writing
this I read only published numbers from #1469, #1471 and #1482 (the three samples' none / F4-alone values, Δ per seed, and ρ(F4, Φ), ρ(F4, F6)
per sample), and did a back-of-envelope calculation from them to form the predictions below.

## Why

#1482 pooled the F4 masking: Δ (F4-alone − none, the rise in Spearman ρ(Φ, F6) once forms are compared within F4 level) is +0.0646 for seed 71,
+0.0470 for seed 89 and +0.0021 for seed 107; OLD (71 + 89) +0.0471, FRESH (107) +0.0021, D = OLD − FRESH = +0.0450 [−0.0015, +0.0907]. Its note
was that F4 tracks Φ equally in both samples (+0.46) but tracks fixed points less in FRESH (ρ(F4, F6) −0.056 vs −0.011). **Do the three correlations
ρ(Φ, F6), ρ(F4, Φ), ρ(F4, F6) reproduce Δ in each seed, and what makes seed 107's Δ small?**

## The decomposition (an exact identity, fixed here)

On a set of forms with a = ρ(F4, Φ), b = ρ(F4, F6), n = ρ(Φ, F6) ("none"), strat = pooled within-F4-level ρ(Φ, F6) (#1469):

- **partial** = (n − a·b) / √((1 − a²)(1 − b²)) — the link between Φ and F6 once F4 is removed as a straight-line (rank) covariate; it uses only the three correlations.
- Δ_obs = strat − n = **Δ_partial + R**, where Δ_partial = partial − n and **R = strat − partial** is whatever the three correlations do not carry
  (F4 acting level by level instead of as a straight line).
- Δ_partial = **T1 + T2** exactly, with **T1 = −a·b / √((1 − a²)(1 − b²))** (F4 tied to Φ and, oppositely, to F6: the suppression term) and
  **T2 = n·(1 / √((1 − a²)(1 − b²)) − 1)** (rescaling of the baseline link).

## Data and units (no new scoring, no new PyPhi runs beyond the 3-row spot check)

- Streams copied unchanged from #1469 (seeds 71, 89) and #1471 (seed 107); exact IIT 4.0, PyPhi pinned at b78d0e342, `/workspace/obgs-venv/bin/python`;
  `graphillion` is an import stub (disclosed in FINDINGS.md). Definitions of F4, F9, F6, ρ (Spearman) as in #1461–#1482.
- **Sample level:** OLD = common set of seeds 71 + 89 (2,629 forms, 13 F4 levels), FRESH = common set of seed 107 (1,566 forms, 12 levels), as in #1469 / #1471 / #1482.
- **Seed level:** forms of the common sets by seed, F4 levels with ≥ 30 such forms (#1482's seed-term variant: seed 71 671 forms, seed 89 1,840, seed 107 1,566).
- Every quantity (n, a, b, strat, partial, Δ_obs, Δ_partial, R, T1, T2) is computed on each unit by the same code; strat uses within-level centred ranks.

## Bootstrap

2,000 resamples, percentile 95%. Sample level: OLD and FRESH resampled independently from their own common sets with original labels, each with its
own numpy `default_rng(11)` (the #1469 / #1471 / #1482 procedure). Seed level: one numpy `default_rng(11)`, resampling within seed in order 71, 89, 107
(the #1482 seed-term procedure). Contrasts (OLD − FRESH) use the same resamples.

## Call rules

- **Reproduced.** R's interval includes 0 → `REPRODUCED` (the three correlations carry Δ within chance); otherwise `NOT_REPRODUCED`.
- **Explanation of FRESH's small Δ**, for each component c ∈ {Δ_partial, T1, R, T2}: contrast C_c = c_OLD − c_FRESH (D = C_Δpartial + C_R).
  `EXPLAINS` if the interval of C_c has lower bound > 0; `CONTRIBUTES` if the point estimate is positive and at least 25% of D but the interval includes 0;
  `NO` otherwise.
- **Overall.** `NOT_EXPLAINED_BEYOND_NOISE` if no component is `EXPLAINS`.

## Candidate explanations of seed 107's small Δ (to be tested by the contrasts)

- **E1 — weaker suppression (T1).** FRESH's F4 tracks F6 less (b near 0), so there is less to unmask. Prediction: T1 OLD ≈ +0.029, FRESH ≈ +0.006; contrast about +0.024, `CONTRIBUTES`.
- **E2 — less level-by-level structure (R).** Prediction: R OLD ≈ +0.013, FRESH ≈ −0.012; contrast about +0.025, `CONTRIBUTES`.
- **E3 — a higher baseline (T2).** FRESH's none is higher (+0.070 vs +0.041), which rescales to a larger T2. Prediction: T2 contrast about −0.003, `NO`.
- **E4 — together** (Δ_partial = T1 + T2): contrast about +0.02, `CONTRIBUTES`.

## Controls (must pass, else the run stops)

- Gate; PyPhi spot recompute of the first triadic row of seeds 71, 89, 107; 4,787 triadic forms with attractor count and basin entropy recomputed equal the CSV.
- #1469 / #1471 / #1482: OLD common set 2,629 forms: none +0.0406, F4-alone +0.0877, Δ +0.0471 [+0.0209, +0.0745]; FRESH 1,566: none +0.0701, F4-alone +0.0722,
  Δ +0.0021 [−0.0340, +0.0405]; D +0.0450 [−0.0015, +0.0907]; per-seed Δ +0.0646 [+0.0168, +0.1152], +0.0470 [+0.0145, +0.0796], +0.0021 [−0.0346, +0.0379] on 671 / 1,840 / 1,566 forms;
  ρ(F4, Φ) OLD +0.4615, FRESH +0.4486; ρ(F4, F6) OLD −0.0558, FRESH −0.0112 (all gating, 4 dp).
- Identities: Δ_obs = Δ_partial + R and Δ_partial = T1 + T2 to 1e-12 in every unit and resample.

## Hypotheses (each counted true or false against the call rules)

- **H1.** R_OLD is `REPRODUCED`.
- **H2.** R_FRESH is `REPRODUCED`.
- **H3.** E4: the Δ_partial contrast is `CONTRIBUTES`.
- **H4.** E2: the R contrast is `CONTRIBUTES`.
- **H5.** E1: the T1 contrast is `CONTRIBUTES`.
- **H6.** E3: the T2 contrast is `NO`.
- **H7.** Δ_partial for seed 107 is the smallest of the three seeds' Δ_partial (point estimates).
- **H8.** R is `REPRODUCED` in all three seeds.
- **H9.** The overall call is `NOT_EXPLAINED_BEYOND_NOISE`.

My prediction: H1–H7 and H9 true; **H8 false** (at least one seed's residual excludes 0). Least sure of H1, H2, H8 (about 55–60%).
