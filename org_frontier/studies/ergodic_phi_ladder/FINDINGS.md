# ergodic_phi_ladder — findings

**Verdict: SPLIT_ONLY.** The link between Φ_MIP and ergodic richness found in PR #1362 is the
triadic/dyadic split and nothing more. Among triadic forms, a higher Φ does not go with more
attractors or higher basin entropy past the 0.20 margin, and mean basin entropy does not rise
step by step up the Φ levels. A plain yes/no "is it triadic" indicator correlates with basin
entropy slightly more strongly (ρ = 0.3610) than Φ itself does (ρ = 0.3521). This matches the
written prediction.

Hypotheses committed alone in `58b46035` before `study.py` existed. The 4,096 forms were
recomputed from scratch in 355.15 s with 3 workers (shared box under heavy load). Gate passed
(memoryless triadic Φ = 2; sticky dyadic Φ = 0). The recomputed Φ, attractor count and basin
entropy match #1362's `results/forms.csv` on all 4,096 rows, and the whole-family correlations
reproduce exactly (ρ_entropy 0.3521, ρ_count 0.3750, p 0.0005).

## Results

| Φ level | forms | mean basin entropy | mean attractors |
|---:|---:|---:|---:|
| 0 (dyadic) | 1,808 | 0.2281 | 1.3186 |
| 0.415037 | 856 | **0.5579** | 1.8037 |
| 0.5 | 24 | 0.0000 | 1.0000 |
| 0.830075 | 824 | **0.3922** | 1.6117 |
| 1 | 72 | 0.5436 | 2.0000 |
| 1.5 | 8 | 1.2500 | 2.5000 |
| 2 | 496 | 0.7002 | 2.0806 |
| 6 | 8 | 0.5436 | 2.0000 |

| test | value |
|---|---:|
| triadic forms only (2,288): ρ(Φ, basin entropy) | 0.0477 (p 0.0120) |
| triadic forms only: ρ(Φ, attractor count) | 0.0908 (p 0.0005) |
| whole family: ρ(triadic yes/no, basin entropy) | 0.3610 |
| whole family: 0.80 × ρ(Φ, basin entropy) | 0.2817 |

## Hypotheses

| hypothesis | result |
|---|---|
| H1 triadic only, ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **REFUTED** (0.0477; p passes, size fails) |
| H2 triadic only, ρ(Φ, count) ≥ 0.20, p < 0.05 | **REFUTED** (0.0908; p passes, size fails) |
| H3 mean entropy non-decreasing over levels with ≥ 30 forms | **REFUTED** (0.5579 at 0.415037 drops to 0.3922 at 0.830075) |
| H4 ρ(triadic yes/no, entropy) ≥ 0.80 × ρ(Φ, entropy) | **SUPPORTED** (0.3610 ≥ 0.2817) |

## Reading

Once a form is triadic, how large its Φ is says almost nothing about how many ways it can settle.
The step from Φ = 0 to the lowest triadic level (0.415037) carries the jump in basin entropy
(0.2281 to 0.5579); the next level down the ladder, 0.830075, is lower again (0.3922). The
within-triadic correlations are statistically detectable on 2,288 forms but small (0.05 and 0.09).

So the #1362 result should be read as "triadic forms have richer ergodic structure than dyadic
forms", not "more Φ, more richness". This also fits B4 (#1360): there, the mediator's place in
the complex barely mattered once a form had a complex.

## Limits

Three nodes, each reading the other two, no self-input — the same family as #1362, so this is a
decomposition of that result, not a replication on new forms. Three Φ levels (0.5, 1.5, 6) have
fewer than 30 forms and are shown but not scored. No organization is measured.

## Reproduce

```
python org_frontier/studies/ergodic_phi_ladder/study.py --compute --jobs 3  # ~2-6 min
python org_frontier/studies/ergodic_phi_ladder/study.py --ci                # gate, recompute 41 rows, score
```

Output of the `--compute` run: `results/compute_output.txt`; of the `--ci` run: `results/analyze_output.txt`.
