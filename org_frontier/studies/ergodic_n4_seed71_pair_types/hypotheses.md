# ergodic_n4_seed71_pair_types — pre-registered hypotheses

Written and committed before any script for this study exists. No pair-type, edge-count or counterfactual statistic has been computed on any data.
Before writing this I read only published numbers from #1497 and #1499: the seed-71 gap G = +0.1141 in ρ(F4, F6), the F6 = 0 shares by F4 level
(seed 71 0.1724 → 0.5000 from F4 = 5.25 to 7.00; others 0.2289 → 0.3496), and the #1499 counterfactual C1 explained share +1.0312.

## Why

#1499 found that seed 71's gap comes from where its no-fixed-point (F6 = 0) forms sit: their share climbs with F4 in seed 71 and is flatter in seeds 89 and 107.
**Does a structural feature of the form — F9, the mutual-pair-type counts, or signed edge counts — explain seed 71's higher F6 = 0 share at high F4?**
Node sensitivities are excluded, because a parallel round is testing them on a different link.

## Features (from the spec, using the edge signs already used for F9 in #1461–#1499)

For each ordered pair (source → target) the edge sign is +, −, 0 (sign depends on context) or none (no effect), as in the F9 code.
Over the 6 unordered node pairs:
- **F9** = number of mutual pairs with opposite signs (mixed, +/−), as before.
- **PP** = number of mutual pairs with both signs + ; **MM** = number with both signs − ; **SAME** = PP + MM.
- **MIXED** = F9 (same quantity, listed for clarity).
- Signed edge counts over the 12 ordered edges: **EPOS** = number of + edges; **ENEG** = number of − edges; **EZERO** = number of context-dependent (0) edges; **ENONE** = number of absent edges.
No node sensitivity is used.

## Data and units (no new scoring, no new PyPhi runs beyond spot checks)

- Streams copied unchanged: seeds 71, 89 (#1469), 107 (#1471). Exact IIT 4.0, PyPhi pinned at b78d0e342, `/workspace/obgs-venv/bin/python`;
  `graphillion` is an import stub (disclosed in FINDINGS.md). Definitions of F4, F9, F6 as in #1461–#1499.
- **Units (as in #1482–#1499):** within each sample (OLD = seeds 71 + 89; FRESH = seed 107) the common set of (F4, F9) cells with ≥ 30 forms; split by seed,
  keeping F4 levels with ≥ 30 forms of that seed. Expected: seed 71 671, seed 89 1,840, seed 107 1,566 forms (controls). **Others** = seeds 89 + 107 pooled (3,406 forms).
- **High F4** = F4 ≥ 6.25 (8·F4 ≥ 50), within the units. **Target set** = forms of the unit with high F4. **Outcome** = share of F6 = 0 forms in the target set.
  **Gap_hi = p0_71 − p0_others** on the target set (positive when seed 71 has more F6 = 0 forms at high F4).

## Tests (fixed here)

1. **Descriptive.** On the target set: mean of each feature for seed 71 and the others, difference with bootstrap interval; and the F6 = 0 share by feature value where a value has ≥ 20 forms in both.
2. **Re-weighting counterfactual, forward.** Seed 71's target set is re-weighted so that its distribution of a feature equals the others' distribution of that feature
   (form weight = others' share at the feature value / seed 71's share at that value). Weighted share of F6 = 0 = Σ w·1[F6 = 0] / Σ w.
   **Explained share E_f = (p0_71 − p0_71^reweighted) / Gap_hi.** Features tested: F9, PP, MM, SAME, EPOS, ENEG, EZERO; and the joint (F9, SAME) distribution.
3. **Reverse counterfactual.** The others' target set is re-weighted so that its feature distribution equals seed 71's; explained share
   E_f^rev = (p0_others^reweighted − p0_others) / Gap_hi.
   Calls for each E (forward and reverse): `EXPLAINS` if the point ≥ 0.50 and the interval's lower bound > 0.25; `PARTIAL` if the point > 0.25; `NO` otherwise.
   A feature value present in one set but not the other gets weight 0 for the forms there and is counted (reported).
4. **Held-fixed check.** Within each value of the feature with the largest forward explained share, the F6 = 0 share difference (seed 71 − others) on the target set, pooled over values with ≥ 20 forms in both
   (weighted by the pooled count), with a bootstrap interval.

**Bootstrap:** 2,000 resamples, forms resampled within each seed unit (71, 89, 107 separately; one numpy `default_rng(11)`, seeds in order 71, 89, 107), percentile 95%.

## Controls (must pass, else the run stops)

- Gate (memoryless triadic Φ = 2.000000, sticky dyadic Φ = 0.000000); PyPhi spot recompute of the first triadic row of seeds 71, 89 and 107;
  attractor count and basin entropy recomputed from spec equal the CSV for all 4,787 triadic forms; count − cycles = fixed points.
- #1494 / #1497 / #1499 controls: seed units 671 / 1,840 / 1,566 forms; ρ(F4, F6) = −0.1436 / −0.0457 / −0.0112; F6 = 0 counts 214 (seed 71) and 997 (others).
- Feature identity: PP + MM + MIXED + (pairs that are not mutual with definite signs) = 6 for every form; EPOS + ENEG + EZERO + ENONE = 12.

## Predictions

#1491 found that negative mutual pairs (F9) go with more long cycles and fewer fixed points in the Φ–cycle link, so F9 and ENEG are my leading candidates,
but I do not know whether they differ between seeds. I expect at most a partial explanation.

## Hypotheses

- **H1.** Gap_hi is positive with a 95% lower bound > 0.
- **H2.** No single feature among F9, PP, MM, SAME, EPOS, ENEG, EZERO is `EXPLAINS` in the forward counterfactual.
- **H3.** The joint (F9, SAME) counterfactual is not `EXPLAINS` forward.
- **H4.** F9's forward explained share is positive (point > 0).
- **H5.** ENEG's forward explained share is positive (point > 0).
- **H6.** For every feature, the forward and reverse explained shares have the same sign.
- **H7.** The mean F9 on the target set differs between seed 71 and the others with an interval that excludes 0.
- **H8.** In the held-fixed check, the pooled F6 = 0 share difference (seed 71 − others) stays positive with a lower bound > 0.

My prediction: H1, H2, H3, H6, H8 true; H4, H5, H7 uncertain. Least sure of H2 and H3 (about 60%).
