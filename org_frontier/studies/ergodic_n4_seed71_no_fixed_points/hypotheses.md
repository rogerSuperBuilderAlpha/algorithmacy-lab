# ergodic_n4_seed71_no_fixed_points — pre-registered hypotheses

Written and committed before any script for this study exists. No share, profile or counterfactual statistic has been computed on any data.
Before writing this I read only published numbers from #1494 and #1497: ρ(F4, F6) −0.1436 (seed 71, 671 forms), −0.0457 (seed 89, 1,840),
−0.0112 (seed 107, 1,566); others (89 + 107) −0.0296; G = +0.1141 [+0.0311, +0.1915]; the F6 = 0 group: n 214 in seed 71 and 997 in the others,
influence +0.1853 (seed 71) and +0.0646 (others), share +1.8666 [+0.8358, +4.6472]; and the level mean-F6 differences.

## Why

#1497 found that seed 71's difference in ρ(F4, F6) sits with its forms that have **no fixed point** (F6 = 0). **Is seed 71's gap explained by having
more F6 = 0 forms at high F4, or by a different F4 profile among the F6 = 0 forms (or among the others)?**

## Data and units (no new scoring, no new PyPhi runs beyond spot checks)

- Streams copied unchanged: seeds 71, 89 (#1469), 107 (#1471). Exact IIT 4.0, PyPhi pinned at b78d0e342, `/workspace/obgs-venv/bin/python`;
  `graphillion` is an import stub (disclosed in FINDINGS.md). Definitions of F4, F9, F6 and ρ (Spearman) as in #1461–#1497.
- **Units (as in #1482–#1497):** within each sample (OLD = seeds 71 + 89; FRESH = seed 107) the common set of (F4, F9) cells with ≥ 30 forms; split by seed,
  keeping F4 levels with ≥ 30 forms of that seed. Expected: seed 71 671, seed 89 1,840, seed 107 1,566 forms (controls). **Others** = seeds 89 + 107 pooled
  (3,406 forms). Gap **G = b_others − b_71**, b = ρ(F4, F6).

## Tests (fixed here)

1. **Share of F6 = 0 forms, overall and by F4 level.** p0_s = share of forms with F6 = 0 in seed s; by level, p0_s(k). Also the share of F6 = 0 forms among
   the F6 = 0 forms at each level is not needed; report p0 by level for seed 71 and the others, with the difference and bootstrap intervals, and the
   overall shares.
2. **F4 profile of the F6 = 0 forms.** Mean F4 (in units of F4) of the F6 = 0 forms and of the F6 > 0 forms, for seed 71 and the others; differences with intervals.
3. **Counterfactuals (weighted Spearman; re-weighting seed 71 toward the others, and the others toward seed 71).** Weighted Spearman = weighted Pearson
   correlation of the midranks of F4 and F6 computed on the unit as observed (ranks fixed), with form weights.
   - **C1 prevalence:** seed 71 re-weighted so that within each F4 level its share of F6 = 0 forms equals the others' share at that level
     (F6 = 0 forms weighted by p0_others(k) / p0_71(k), F6 > 0 forms by (1 − p0_others(k)) / (1 − p0_71(k)); level totals unchanged). Explained share E1 = (b_C1 − b_71) / G.
   - **C2 profile of the F6 = 0 forms:** seed 71 re-weighted so that the F4 distribution of its F6 = 0 forms equals that of the others' F6 = 0 forms, with the
     total weight of F6 = 0 and of F6 > 0 forms unchanged (F6 = 0 forms at level k weighted by [share of others' F6 = 0 forms at k] / [share of seed 71's F6 = 0 forms at k]).
     Explained share E2 = (b_C2 − b_71) / G.
   - **C3 profile of the F6 > 0 forms:** the same for the F6 > 0 forms. Explained share E3 = (b_C3 − b_71) / G.
   - **C4 all three:** C1, C2 and C3 applied together (equivalently, seed 71 reweighted so that its joint F4 × (F6 = 0) distribution equals the others'). Explained share E4.
   - Calls for each E: `EXPLAINS` if the point ≥ 0.50 and the interval's lower bound > 0.25; `PARTIAL` if the point > 0.25; `NO` otherwise.
4. **Exact level decomposition of ρ (rank covariance).** With ranks of F4 and F6 over the unit, ρ = Σ_i (r_x,i − r̄_x)(r_y,i − r̄_y) / √(Σ(r_x − r̄_x)² Σ(r_y − r̄_y)²).
   Level contribution L_k = Σ_{i in level k} (r_x,i − r̄_x)(r_y,i − r̄_y) / √(…), so Σ_k L_k = ρ exactly. Split each L_k into the part from F6 = 0 forms and the part from
   F6 > 0 forms. Report L_k and the two parts for seed 71 and the others, and the difference (others − seed 71) by level, with intervals; call the level
   with the largest |difference| the leading level. Check Σ_k L_k = ρ to 1e-12.

**Bootstrap:** 2,000 resamples, forms resampled within each seed unit (71, 89, 107 separately; one numpy `default_rng(11)`, seeds in order 71, 89, 107),
percentile 95%. **Levels for the counterfactuals:** the F4 levels present in seed 71's unit; where a level has no F6 = 0 (or no F6 > 0) form in a resample the
weight is set to 1 for that group and the resample is counted (reported).

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000); PyPhi spot recompute of the first triadic row of seeds 71, 89 and 107;
  attractor count and basin entropy recomputed from spec equal the CSV for all 4,787 triadic forms; count − cycles = fixed points.
- #1494 / #1497 controls: seed units 671 / 1,840 / 1,566 forms; ρ(F4, F6) = −0.1436 / −0.0457 / −0.0112; others −0.0296; G +0.1141 (4 dp); F6 = 0 counts 214 (seed 71) and 997 (others).

## Predictions

From #1497, seed 71 has fewer fixed points at high F4 (mean F6 lower by 0.22–0.23 at F4 = 6.75 and 7.00) and more at F4 = 5.50. I expect seed 71 to have
a higher share of F6 = 0 forms at high F4, and that the prevalence counterfactual C1 explains at least half of the gap, while the profile counterfactuals explain less.

## Hypotheses

- **H1.** The overall share of F6 = 0 forms is higher in seed 71 than in the others, with an interval for the difference (seed 71 − others) whose lower bound is > 0.
- **H2.** At the two highest F4 levels of seed 71's unit (6.75 and 7.00), the share of F6 = 0 forms is higher in seed 71 than in the others (point estimates).
- **H3.** C1 (prevalence) is `EXPLAINS`.
- **H4.** C2 (profile of the F6 = 0 forms) is not `EXPLAINS`.
- **H5.** C4 (all three) has explained share ≥ 0.50.
- **H6.** The mean F4 of the F6 = 0 forms is higher in seed 71 than in the others (point estimate).
- **H7.** In the exact level decomposition, the F6 = 0 part of the level contributions accounts for at least half of G (sum over levels of the F6 = 0 part of (others − seed 71), divided by G, ≥ 0.50).
- **H8.** G is positive with a 95% lower bound > 0.

My prediction: all eight true; least sure of H3 and H7 (about 60%).
