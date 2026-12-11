# ergodic_richness_full_family — findings

**Verdict: RICHNESS_TRACKS_PHI.** On the complete three-node family (4,096 forms, each node reading
the other two), whole-form Φ_MIP rank-correlates with basin entropy (ρ = **0.3521**) and with
attractor count (ρ = **0.3750**), both past the 0.20 margin, with no permuted value reaching either
(p = 0.0005, the floor for 2,000 permutations). This reverses B5's `NO_ENSEMBLE_LINK` on the
strict-mediation slice, and it refutes my written prediction.

Hypotheses committed alone in `5c032a96` before `analyze_full.py` existed. Computation: 4,096 forms
in 90.20 s, 3 workers. Controls passed: memoryless triadic Φ = 2, sticky dyadic Φ = 0 (C1); the 256
strict-mediation forms inside this family reproduce B5 exactly — 24 triadic, ρ_entropy 0.1015,
ρ_count 0.1286 (C2).

## Results

| | full family (4,096) | B5 strict slice (256) |
|---|---:|---:|
| triadic forms | 2,288 | 24 |
| ρ(Φ, basin entropy) | **0.3521** | 0.1015 |
| ρ(Φ, attractor count) | **0.3750** | 0.1286 |
| mean entropy, triadic / dyadic | 0.5251 / 0.2281 (gap 0.2970) | 0.4685 / 0.2521 |
| mean attractors, triadic / dyadic | 1.7955 / 1.3186 (gap 0.4769) | 1.6667 / 1.3448 |

On the 3,840 forms outside the strict slice (the ones where parties also read each other),
ρ(Φ, basin entropy) = 0.3459, p = 0.0005.

Whole-form Φ takes eight values on the family: 0 (1,808 forms), 0.415037 (856), 0.5 (24),
0.830075 (824), 1 (72), 1.5 (8), 2 (496), 6 (8). (Descriptive count from `results/forms.csv`.)

## Hypotheses

| hypothesis | result |
|---|---|
| H1 ρ(Φ, entropy) ≥ 0.20, p < 0.05 | **SUPPORTED** (0.3521) |
| H2 ρ(Φ, count) ≥ 0.20, p < 0.05 | **SUPPORTED** (0.3750) |
| H3 triadic mean entropy ≥ 0.1 bits higher | **SUPPORTED** (0.2970) |
| H4 triadic mean count ≥ 0.5 higher | **REFUTED** (0.4769) |
| H5 back-channel forms alone, H1 rule | **SUPPORTED** (0.3459) |

Prediction written in hypotheses.md: `NO_ENSEMBLE_LINK`, H3 held, H4 refuted. The verdict
prediction failed; H3 and H4 went as predicted.

## Reading

B5's null was a property of the strict-mediation slice, where only 24 of 256 forms are triadic and
Φ takes three values. Once the parties may also read each other, more than half the forms are
triadic, Φ takes eight values, and Φ and ergodic richness move together at a moderate rank
correlation. The class-mean attractor gap (0.4769) still sits just under B1's 0.5 margin.

Read with `studies/ergodic_core_components/` (B4) on the same 4,096 forms: there, whether the
mediator sits in the major complex barely moved attractor count once a form had any complex. The
two results fit together if what tracks richness is irreducibility of the form, not the mediator's
place in it. That joint reading is post hoc.

## Limits

Three nodes only; every node reads the other two, no self-input. A rank correlation of 0.35 on an
eight-level Φ ladder is moderate, not tight. No organization is measured.

## Reproduce

```
python org_frontier/studies/ergodic_richness_full_family/analyze_full.py --compute --jobs 4  # ~1.5 min
python org_frontier/studies/ergodic_richness_full_family/analyze_full.py --ci                # ~30 s; recomputes the 256 strict rows
```

Output of the `--ci` run: `results/analyze_output.txt`.
