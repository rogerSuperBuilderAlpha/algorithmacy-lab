# Abstention: does the party-noise factor have a one-sided twin?

Fixed before this study's computation (committed before `run.py` existed).

## Gap

`factor_crossover` and `factor_branches` found that when each party's copy of the coordinator S is *flipped* with
probability ε (both directions), the whole group's Φ is Φ(η, 0) × min(1/(1 + (ε/(1 − ε))^n), R (1 − ε)^n) for
ordinary rules at ε ≤ 0.4 (R = groups too small to settle the vote alone). Abstention is a one-sided version: with
probability a a party fails to copy S and shows "no" (0) instead. Whether the same two curves, with a one-sided
likelihood ratio, describe it is untested. The factor came from a posterior: the chance that S is faithful given that
all n parties agree, 1/(1 + r^n) with r the odds of a flip. Under abstention, the all-"no" parties are equally
likely to come from S = 0 (probability 1) and from S = 1 with every party abstaining (probability a^n), so the
natural one-sided analogue is factor′ = 1/(1 + a^n).

## Values already seen (disclosed)

The two-sided results above, for the same six rules at η = 0.2 (all six were in `factor_crossover`). Nothing has
been computed under abstention.

## Model

As in `factor_crossover`: probe 464 `input_tpm` at η = 0.2, then, for each party column, P(party = 1) is multiplied by
(1 − a) (the party copies S with probability 1 − a and shows 0 otherwise). Whole Φ = maximum over reachable states of
the full group's raw φ (IIT 4.0, PyPhi pin `b78d0e342`). Φ(η, 0) is measured in this study. A case is predicted if
|Φ(η, a) / Φ(η, 0) − P| ≤ 1e-9, where P is the "predicted ratio" below (ordinary floating-point arithmetic).

## Predictions

| rule | n | R | a | factor′ 1/(1+a^n) | R(1−a)^n | predicted ratio | curve | claim |
|---|---:|---:|---:|---:|---:|---:|---|---|
| MAJ3 | 3 | 4 | 0.1 | 0.999001 | 2.916000 | 0.999001 | factor′ | H1 |
| MAJ3 | 3 | 4 | 0.2 | 0.992063 | 2.048000 | 0.992063 | factor′ | H1 |
| MAJ3 | 3 | 4 | 0.3 | 0.973710 | 1.372000 | 0.973710 | factor′ | H1 |
| MAJ3 | 3 | 4 | 0.4 | 0.939850 | 0.864000 | 0.939850 | counting | H1 |
| MAJ3 | 3 | 4 | 0.5 | 0.888889 | 0.500000 | 0.888889 | counting | H1 |
| 1112q3 | 4 | 8 | 0.1 | 0.999900 | 5.248800 | 0.999900 | factor′ | H1 |
| 1112q3 | 4 | 8 | 0.2 | 0.998403 | 3.276800 | 0.998403 | factor′ | H1 |
| 1112q3 | 4 | 8 | 0.3 | 0.991965 | 1.920800 | 0.991965 | factor′ | H1 |
| 1112q3 | 4 | 8 | 0.4 | 0.975039 | 1.036800 | 0.975039 | factor′ | H1 |
| 1112q3 | 4 | 8 | 0.5 | 0.941176 | 0.500000 | 0.941176 | counting | H1 |
| 1113q3 | 4 | 7 | 0.1 | 0.999900 | 4.592700 | 0.999900 | factor′ | H1 |
| 1113q3 | 4 | 7 | 0.2 | 0.998403 | 2.867200 | 0.998403 | factor′ | H1 |
| 1113q3 | 4 | 7 | 0.3 | 0.991965 | 1.680700 | 0.991965 | factor′ | H1 |
| 1113q3 | 4 | 7 | 0.4 | 0.975039 | 0.907200 | 0.975039 | counting | H1 |
| 1113q3 | 4 | 7 | 0.5 | 0.941176 | 0.437500 | 0.941176 | counting | H1 |
| 2of4 | 4 | 5 | 0.1 | 0.999900 | 3.280500 | 0.999900 | factor′ | H2 |
| 2of4 | 4 | 5 | 0.2 | 0.998403 | 2.048000 | 0.998403 | factor′ | H2 |
| 2of4 | 4 | 5 | 0.3 | 0.991965 | 1.200500 | 0.991965 | factor′ | H2 |
| 2of4 | 4 | 5 | 0.4 | 0.975039 | 0.648000 | 0.648000 | counting | H2 |
| 2of4 | 4 | 5 | 0.5 | 0.941176 | 0.312500 | 0.312500 | counting | H2 |
| 1122q3 | 4 | 6 | 0.1 | 0.999900 | 3.936600 | 0.999900 | factor′ | H2 |
| 1122q3 | 4 | 6 | 0.2 | 0.998403 | 2.457600 | 0.998403 | factor′ | H2 |
| 1122q3 | 4 | 6 | 0.3 | 0.991965 | 1.440600 | 0.991965 | factor′ | H2 |
| 1122q3 | 4 | 6 | 0.4 | 0.975039 | 0.777600 | 0.777600 | counting | H2 |
| 1122q3 | 4 | 6 | 0.5 | 0.941176 | 0.375000 | 0.375000 | counting | H2 |
| 1112q2 | 4 | 4 | 0.1 | 0.999900 | 2.624400 | 0.999900 | factor′ | H2 |
| 1112q2 | 4 | 4 | 0.2 | 0.998403 | 1.638400 | 0.998403 | factor′ | H2 |
| 1112q2 | 4 | 4 | 0.3 | 0.991965 | 0.960400 | 0.960400 | counting | H2 |
| 1112q2 | 4 | 4 | 0.4 | 0.975039 | 0.518400 | 0.518400 | counting | H2 |
| 1112q2 | 4 | 4 | 0.5 | 0.941176 | 0.250000 | 0.250000 | counting | H2 |

For the H1 rules (the factor held to ε = 0.4 in `factor_crossover`) the prediction is factor′ alone; for the H2 rules
(the second curve took over before ε = 0.4) it is the lower of factor′ and R (1 − a)^n.

## Outcomes

- H1: all 15 points of MAJ3, (1,1,1,2) q3 and (1,1,1,3) q3 are predicted.
- H2: all 15 points of 2-of-4, (1,1,2,2) q3 and (1,1,1,2) q2 are predicted.
- H3: at a = 1 (everyone abstains, parties constant at 0) whole Φ ≤ 1e-9 for all six rules.
- H4: abstention hurts the whole no more than the same flip rate does: for every rule and every a in 0.1, 0.2, 0.3, 0.4,
  whole Φ(η, a) / Φ(η, 0) ≥ the two-sided ratio at ε = a stored in `factor_crossover/results/results.json`.
