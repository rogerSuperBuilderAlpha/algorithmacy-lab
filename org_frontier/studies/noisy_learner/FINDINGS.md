# Noise on the learner's own update: the strict readers stay at zero, the loose readers fall with g, and the learner dominates

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in `08606318`
before computation. Controls passed: g = 0 reproduces `reader_mixes` or (0, 0, 0.005782, 0.022785) and and (0, 0, 0, 0).

## Whole Φ ("or" at r = 0.1; every r = 0 case and every "and" case is 0 at all g)

| (q_c, q_t) | g = 0 | g = 0.05 | g = 0.1 | g = 0.2 |
|---|---:|---:|---:|---:|
| (3,1) | 0.005782 | 0.005493 | 0.005204 | 0.004626 |
| (2,1) | 0.022785 | 0.021398 | 0.020038 | 0.016831 |

## Strongest unit

The learner alone in 23 of 24 cases, with the same φ in all cases at a given g: 0.879699 (g = 0.05), 0.763197 (g = 0.1), 0.542458
(g = 0.2). The exception is "and" (2,1) r = 0 at g = 0.05, where the strongest unit is {S, P1, P2, P3} (0.968416). Without
update noise the strongest unit was {S, P1, P2, P3} (3,1) "or" r = 0.1 (1.854569) and the learner alone (2,1) "or" r = 0.1 (1.000000).

## Scores

- **H1 SUPPORTED.** "And" at r = 0: whole Φ is 0 for both pairs and all three g.
- **H2 REFUTED.** I predicted "and" at r = 0.1 would be above 0. It is exactly 0 in all six cases.
- **H3 SUPPORTED.** "Or" (3,1) r = 0.1 at g = 0.1 is 0.005204, against 0.0057823642 without noise.
- **H4 SUPPORTED.** "Or" (2,1) r = 0.1 at g = 0.1 is 0.020038, below 0.022785.
- **H5 SUPPORTED.** "Or" (2,1) r = 0.1 at g = 0.2 is 0.016831, below 0.021398 at g = 0.05.
- **H6 REFUTED.** The learner alone is the strongest unit in 23 of 24 cases (at most 10 predicted).

## Post-hoc reading (seen after the run, not predicted)

- The learner-alone values 0.879699 (g = 0.05) and 0.542458 (g = 0.2) are the same numbers as the two-unit group values in
  the earlier noise study (`org_frontier/probes/weighted_quorum/results/noise.csv`, noise 0.05 and 0.20). I did not test why.
- Update noise cuts the number of reachable states to 8 from 5 or 6, because a flipped learner can reach states the latch
  could not.
- Some full-group φ values are negative in single states, as in the earlier reader studies; whole Φ takes the maximum over
  states. Not investigated.
