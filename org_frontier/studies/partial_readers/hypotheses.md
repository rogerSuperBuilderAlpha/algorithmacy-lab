# Only some parties read the learner

Fixed before this study's computation (Nov 28, 2026).

## Gap

`learner_readers` found that when all three parties read the latch learner ("or": P' = S OR L) whole Φ is 0 at r = 0, rises at
r = 0.1 to 0.005782 for (3,1) and 0.022785 for (2,1), and the learner is its own strongest unit in 4 of 8 cases. Its
backlog item 2: what if only one or two of the three parties read the learner?

## Model

As `learner_readers`, latch learner, quota pairs (3,1) and (2,1), mediator S. Parties P1..Pk read L ("or": P' = S OR L), the
remaining 3 − k parties copy S. k ∈ {1, 2}; r ∈ {0, 0.1}: 8 cases. Controls (a gate; the run stops otherwise): k = 0 reproduces
`learning_coordinator` (0, 0, 0.000826, 0.022626) and k = 3 reproduces `learner_readers` "or" (0, 0, 0.005782, 0.022785), each to
1e-6 for (3,1) r = 0, (2,1) r = 0, (3,1) r = 0.1, (2,1) r = 0.1. For every reachable state, φ of every subset from
`new_big_phi.reachable_subsystems`; whole Φ = largest full-group φ; top tie set = subsets within 1e-9 of the largest subset φ.

## Outcomes (threshold 1e-9 unless stated)

- H1: r = 0: whole Φ is 0 for k = 1 and k = 2, both pairs (4 cases).
- H2: (2,1), r = 0.1: whole Φ for k = 1 and k = 2 lies between 0.0181 and 0.0272 (within 20% of 0.022626).
- H3: the learner is alone as the strongest unit (top tie set is exactly {L}) in at least 2 of the 8 cases.
- H4: the group of S and all parties {S, P1, P2, P3} is the strongest unit (its set is in the top tie set) in at least 3 of the 8 cases.
- H5: (3,1), r = 0.1: whole Φ is non-decreasing in k, 0.000826 ≤ k = 1 ≤ k = 2 ≤ 0.005782.

The result is scored as stated; a refuted outcome is reported as refuted.
