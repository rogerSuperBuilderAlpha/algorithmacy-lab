# Only some parties read the learner, "and" version

Fixed before this study's computation (Nov 28, 2026).

## Gap

`learner_readers` tried "and" (P' = S AND L) only with all three parties reading the learner: whole Φ was 0 in all four cases
and the strongest unit was {S, P1, P2, P3} at r = 0 (3.000000), the learner alone for (3,1) r = 0.1 (1.000000), and three tied
groups of S with two parties for (2,1) r = 0.1 (1.236379). `partial_readers` backlog item 2: what if only one or two parties
read the learner this way?

## Model

As `partial_readers`, latch learner, quota pairs (3,1) and (2,1), mediator S, but parties P1..Pk update as P' = S AND L, the other
3 − k copy S. k ∈ {1, 2}; r ∈ {0, 0.1}: 8 cases. Controls (a gate; the run stops otherwise): k = 0 reproduces `learning_coordinator`
(0, 0, 0.000826, 0.022626) and k = 3 reproduces `learner_readers` "and" (0, 0, 0, 0), each to 1e-6, for (3,1) r = 0, (2,1) r = 0,
(3,1) r = 0.1, (2,1) r = 0.1. For every reachable state, φ of every subset from `new_big_phi.reachable_subsystems`; whole Φ = largest
full-group φ; top tie set = subsets within 1e-9 of the largest subset φ.

## Outcomes (threshold 1e-9 unless stated)

- H1: r = 0: whole Φ is 0 for k = 1 and k = 2, both pairs (4 cases).
- H2: (2,1), r = 0.1: whole Φ is above 1e-9 for both k = 1 and k = 2.
- H3: r = 0: the group {S, P1, P2, P3} is in the top tie set in all 4 cases.
- H4: the learner is alone as the strongest unit in at most 2 of the 8 cases.
- H5: whole Φ is at most the k = 0 value (0, 0, 0.000826, 0.022626 by cell, plus 1e-6) in all 8 cases.

The result is scored as stated; a refuted outcome is reported as refuted.
