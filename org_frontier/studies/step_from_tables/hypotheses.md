# Hypotheses: can the step position be derived from the transition table, and does the derivation predict MAJ4 and MAJ5 steps at settings never computed? (written before any new Φ was computed at these settings)

## What is being tested

Earlier studies fitted formulas to step positions (`maj3_boundary_test`, `maj5_formula_test` refuted the fitted "(n−1)" divisor for five voters). This study tests a **derivation** instead. Looking inside one MAJ3 system (η = 0.25, state all-off, ε = 0.43 and 0.44) with PyPhi's own partition scores, I saw that the minimum-information partition switches at the step from "cut one party's outputs" to the full partition, and I worked out the two scores from PyPhi's scoring rule (generalized intrinsic difference). For n equal-weight parties with quota q, let g_k = P(S′ = 1 | k parties on), read off the S column of the transition table (it depends on η and the rule, not on ε). In the all-parties-on state:

- score of cutting one party's outputs = p · log₂(g_n / g′), with g′ = (g_n + g_{n−1}) / 2;
- score of cutting one party's input = p · log₂(2(1 − ε)); the full partition scores exactly n times that (n parties) and has 1/n of the normalizer, so it ties with it;
- the same factor p multiplies both scores in the cause direction and in the effect direction, so the crossing does not depend on which direction limits Φ.

PyPhi minimises the normalized score and breaks ties by the larger Φ, so whole Φ jumps up by a factor of about n where the two one-party cuts score the same:

**ε*(ones) = g_{n−1} / (g_n + g_{n−1}).** The all-parties-off state is the bit-flip dual (`dual_quota_symmetry`): **ε*(zeros) = (1 − g_1) / ((1 − g_0) + (1 − g_1))**. For MAJ3 and MAJ5 with quota 3 the two are equal (self-dual); for MAJ4 with quota 3 they differ.

## What I already saw (disclosed)

- The formulas were found after I had seen these brackets, so reproducing them is retrodiction, not a test: MAJ3 η = 0.25 (0.4375), MAJ4 quota 3 η = 0.25 first step (0.4166663, 0.4166669] and second (0.4807690, 0.4807697], η = 0.30 first (0.4217389, 0.4217395] and second (0.4784857, 0.4784863], MAJ5 quota 3 η = 0.15 (0.4818267, 0.4818275], 0.25 (0.4687494, 0.4687502], 0.30 (0.4662500, 0.4662512]. The derivation gives 0.4375000; 0.4166667, 0.4807692; 0.4217391, 0.4784861; 0.4818269, 0.4687500, 0.4662500, inside every one of them.
- I looked at PyPhi's per-partition scores only for MAJ3 at η = 0.25 (ε = 0.43, 0.44) and for MAJ4 at η = 0.25 (ε = 0.4165, 0.4168), state all-on.
- I computed no whole Φ at any setting below. The new settings (the derivation's own values are written here before any Φ is computed):

| case | n, quota, η | class | predicted ε* |
|---|---|---|---|
| A1 | 4, 3, 0.10 | ones | 0.4428571 |
| A2 | 4, 3, 0.35 | ones | 0.4329787 |
| B1 | 5, 3, 0.10 | ones = zeros | 0.4900000 |
| B2 | 5, 3, 0.35 | ones = zeros | 0.4675735 |
| C1 | 4, 3, 0.10 | zeros | 0.4945205 |
| C2 | 4, 3, 0.35 | zeros | 0.4786130 |
| D1 | 5, 4, 0.25 | ones | 0.4000000 |

## Method (pre-registered)

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), whole Φ = largest Φ over reachable states, `dummy_party_noise.noisy_tpm`. For each case a **window finder**: window = [ε* − 10⁻⁴, ε* + 10⁻⁴]; a = whole Φ at the low end, b = at the high end. The window must show an up-step: b/a > 2 for the first-step cases (A, B, D) and b/a > 1.02 for the second-step cases (C). If not, "no up-step in the window" and every hypothesis needing a bracket for that case is refuted. Otherwise the crossing of √(a·b) is bisected to width ≤ 10⁻⁶ (8 halvings). "Contains" means bracket low − 10⁻⁶ ≤ ε* ≤ bracket high + 10⁻⁶. The jump factor of a bracket is whole Φ at its high end divided by whole Φ at its low end. Runs are chunked: every Φ value is cached to `/workspace` so a restart resumes.

## Predictions

- **H1.** A1 and A2 (MAJ4 first step): up-step in the window and the bracket contains ε*. Predicted: yes, both.
- **H2.** B1 and B2 (MAJ5 quota 3): same. Predicted: yes, both (B1 is at ε = 0.49, close to the decay steps that start near 0.4935, so this is the riskiest).
- **H3.** C1 and C2 (MAJ4 second step, the dual class): same, with window ratio > 1.02. Predicted: yes, both (low confidence for C1: ε* = 0.4945 lies among the decay steps).
- **H4.** D1 (MAJ5 quota 4, η = 0.25): up-step in the window at 0.4000000 and the bracket contains it. Predicted: yes (low confidence: the derivation assumed the all-on state is the one that sets whole Φ at the step; for quota 4 that may not be so).
- **H5.** Jump factor within 2% of n at A1, A2 (n = 4) and B1, B2 (n = 5). Predicted: yes, all four.
- **H6.** At the bracket ends of A1, A2, B1, B2: below the step the minimum-information partition of the state that sets whole Φ cuts the outputs of exactly one party (2 parts, one cut-matrix row nonzero, that of a party); above it has n + 1 parts (full partition). Predicted: yes, all four.

## Control (stop as written if it fails)

The control gate passes, and MAJ4 quota 3 at η = 0.25 gives whole Φ 0.019033 at ε = 0.4165 and 0.075863 at ε = 0.4168, each within 10⁻⁶ of the `maj4_boundary_scan` quick values. If either fails the run stops and reports it; nothing else is scored.

## Scoring rules

Computed from `results/results.json` by `run.py --write`; SUPPORTED or REFUTED per hypothesis (a hypothesis with several cases is supported only if all its cases pass). Anything found after the scores is post-hoc and labelled.
