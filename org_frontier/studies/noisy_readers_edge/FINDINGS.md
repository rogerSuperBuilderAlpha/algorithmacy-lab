# The loose reader's plateau lasts to e = 0.45 and then drops in one step at e = 0.5

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state, r = 0.1. Hypotheses pushed in
`a66afc9b` before computation. Control passed: e = 0.3 reproduces `noisy_readers_wide` in the four cells to 1e-6.

## Whole Φ

| readers | (q_c, q_t) | e = 0.3 | 0.35 | 0.40 | 0.45 | 0.5 |
|---|---|---:|---:|---:|---:|---:|
| and | (3,1) | 0.000621 | 0.000654 | 0.000684 | 0.000712 | 0.000737 |
| and | (2,1) | 0.016877 | 0.017778 | 0.018630 | 0.019418 | 0.020127 |
| or | (3,1) | 0.0057823642 | 0.0057823642 | 0.0057823642 | 0.0057823642 | 0.000723 |
| or | (2,1) | 0.0226255853 | 0.0226255853 | 0.0226255853 | 0.0226255853 | 0.011313 |

## Strongest unit

"Or" (3,1): {S, P1, P2, P3} at e = 0.3, 0.35, 0.40 (1.323462, 1.189134, 1.057680) and the learner alone (1.000000) at 0.45.
"Or" (2,1): the learner alone at every e. "And" (3,1): the learner alone at every e. "And" (2,1): {S, P1, P2, P3} at 0.3 to 0.40
(1.281848, 1.160696, 1.039115), the learner alone at 0.45. The learner alone is the strongest unit in 8 of 12 new cases.

## Scores

- **H1 SUPPORTED.** "Or" (3,1) at e = 0.35 is 0.0057823642.
- **H2 REFUTED.** I predicted "or" (3,1) at e = 0.45 would be below the plateau. It equals the plateau (0.0057823642).
- **H3 SUPPORTED.** All six "or" values at e = 0.35, 0.40, 0.45 equal their plateau (no value is at the e = 0.5 level).
- **H4 SUPPORTED.** "And" (2,1) rises strictly across 0.3 < 0.35 < 0.40 < 0.45 < 0.5.
- **H5 SUPPORTED.** "And" (3,1) rises strictly across the same five points.
- **H6 REFUTED.** The learner alone is the strongest unit in 8 of 12 cases (at most 6 predicted).

## Post-hoc reading (seen after the run, not predicted)

- The fall at e = 0.5 is a jump, not a slope: nothing changes up to 0.45, and then the "or" values are 1/8 and 1/2 of the plateau.
  At e = 0.5 the parties' view of L is independent of L; I did not test whether the same happens just above 0.5.
- For "or" (3,1) the strongest unit switches from {S, P1, P2, P3} to the learner alone between e = 0.40 and 0.45 while whole Φ
  does not change. "And" (2,1) switches in the same interval while its whole Φ keeps rising smoothly. The tops fall steadily with e
  (1.323462, 1.189134, 1.057680 for "or" (3,1)).
- The CI quick state (00000) for "or" (3,1) gives 0.000826, which is not the whole Φ.
- Some full-group φ values are negative in single states, as in the earlier reader studies; whole Φ takes the maximum over
  states. Not investigated.
