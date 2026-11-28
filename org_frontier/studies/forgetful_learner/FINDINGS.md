# Letting the learner forget does not make the group bind, and the learner stays out of the core

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), every reachable subset in every reachable state. Hypotheses pushed in
`f34ffbbb` before computation. Controls passed: f = 0 reproduces `learning_coordinator` (whole Φ 0, 0, 0.000826, 0.022626).

## Setup

As `learning_coordinator` (mediator S, parties P1–P3 copy S, learner L; S's quota is q_c while L = 0, q_t while L = 1),
but the learner forgets: L' = 1 with probability 1 − f when L = 1 or when S and all three parties were 1, otherwise 0.
(3,1) and (2,1) × r ∈ {0, 0.1} × f ∈ {0.1, 0.5} = 8 cases, ~3 min.

## Whole Φ

| (q_c, q_t) | r | f = 0 (latch) | f = 0.1 | f = 0.5 |
|---|---:|---:|---:|---:|
| (3,1) | 0 | 0 | 0 | 0 |
| (2,1) | 0 | 0 | 0 | 0 |
| (3,1) | 0.1 | 0.000826 | 0.000814 | 0.000771 |
| (2,1) | 0.1 | 0.022626 | 0.019801 | 0.009894 |

The strongest unit is {S, P1, P2, P3} without L in all 8 cases (3.000000 at r = 0, 1.854569 at r = 0.1); the full group is
never in the top tie set.

## Scores

- **H1 REFUTED.** I predicted forgetting would make the whole group bind at r = 0. Whole Φ is 0 in all four r = 0 cells.
- **H2 REFUTED.** I predicted that f = 0.5 would sit below f = 0.1 in at least 3 of 4 cells. It does in 2 (both r = 0.1 cells);
  at r = 0 both are 0, equal not lower.
- **H3 REFUTED.** (3,1), r = 0.1, f = 0.1 is 0.000814, below the plain majority's 0.026981 (and just under the latch 0.000826).
- **H4 REFUTED.** The learner is in the strongest unit in 0 of 8 cases (predicted at least 3).
- **H5 SUPPORTED.** Every whole Φ is at most 1.0 (the largest is 0.019801).

## Post-hoc reading (seen after the run, not predicted)

At r = 0.1, whole Φ falls steadily as the forgetting rate rises in both pairs (0.000826, 0.000814, 0.000771; 0.022626, 0.019801,
0.009894), so forgetting hurts a little and the one-way latch is not the reason the learner stays out. This is two pairs and
three values of f; not a tested rule, and I have no explanation for why the learner stays outside the core.

## Limits

One learning event, two quota pairs, two forgetting rates, r ∈ {0, 0.1}. The CI check covers one state of two cases.
