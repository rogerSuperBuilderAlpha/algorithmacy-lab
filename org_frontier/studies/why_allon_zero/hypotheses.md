# Why is the whole-group score exactly 0 when the mediator and all three parties are on?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `learner_two_relays`, backlog item 2.

## Gap

`learner_two_relays` found that, in each of the three loose seven-person networks, the only learner-on states with whole-group φ exactly 0 are the four states where the mediator and all three parties are on, and the two relays are free: 1111001, 1111101, 1111011, and 1111111 (bits in order S, P1, P2, P3, B1, B2, L). In each tight network those same four states also score 0, along with six others, which this study does not try to name in advance.

The earlier five-person studies found that cutting only the links into the learner scores 0 whenever the learner is already on, because the learner then stays on no matter what the others do. That cut scoring 0 would cap the whole-group score at 0, but it does not explain why some learner-on states have a cheaper (negative) cut and these four do not.

This study asks whether, at those four states, the cheapest cut is that incoming-only isolation of the learner, scoring exactly 0, with matching before-and-after probability lists.

## What I did before writing this (disclosure, not blind)

I read the published `learner_two_relays` findings, including the four state names, the counts (4 of 64 loose, 10 of 16 tight), and the featured whole-group scores. I have not looked up the cheapest-cut strings at those states, and I have not scored the incoming-only cut on the seven-person network. I have read the published model rule: the learner turns on when the mediator and all three parties are on, and then stays on.

## Model

Exactly the `learner_two_relays` seven-person network: mediator S, parties P1 P2 P3, relays B1 B2, learner L, q = 0.1, r = 0.1, the same six cells (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5). Only the four states 1111001, 1111101, 1111011, and 1111111 are scored in the new run, plus one published contrast state.

For each of those 24 cell-and-state cases:

- Whole-group φ and the cheapest-cut string are computed with `sia`.
- The incoming-only isolation of L is the 7×7 cut matrix that blocks every link into L and leaves every other link in place (cut string `00000010000001000000100000010000001000000100000000`). It is scored with `evaluate_partition`.
- The full forward and partitioned probability lists on both the cause side and the effect side are recorded for that cut.
- The TPM is inspected for L's next-state rule: for every 7-bit input state, P(L_{t+1} = 1 | state) is recorded.

The contrast case is the published tight (2,1) "and" e = 0.0 state 0000001, whose whole-group score was −0.1313205008749592.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; the published five-person (2,1) "and" e = 0.0 state 00001 control from `learner_two_relays` (whole-group φ = −0.16212407515427057 to 1e-9, MIP `0000100001000010000111110`, incoming-only φ = 0 to 1e-12); and at the new tight (2,1) "and" e = 0.0 state 0000001, whole-group φ recovers −0.1313205008749592 to 1e-9.

Vectors are compared with maximum absolute difference. "Exactly 0" and "identical" mean that difference is ≤ 1e-12. Cut strings are the flattened 0/1 cut matrix, row-major, as in `why_the_cuts_tie`.

## Outcomes

- H1 (confirmation of the published post-hoc zeros, scored on a fresh `sia`): in all 24 cases, whole-group φ is exactly 0 at the four named states.
- H2: in all 24 cases, the incoming-only isolation of L scores exactly 0.
- H3 (risky): in all 24 cases, the cheapest-cut string is that incoming-only isolation of L.
- H4: in all 24 cases, on both the cause side and the effect side, the incoming-only cut's full partitioned probability list equals its full forward list.
- H5 (from the published latch rule, recorded as a check): in every cell, P(L_{t+1} = 1 | state) = 1 whenever L = 1, and does not depend on the other six bits (maximum absolute difference across those 64 states ≤ 1e-12).
- H6 (contrast): at tight (2,1) "and" e = 0.0 state 0000001, the incoming-only isolation of L still scores exactly 0, but the cheapest-cut string is not that incoming-only isolation.

If H1, H2, and H4 hold, the reading is that at these states the free incoming-only cut is available, and no cheaper cut is found, so the whole-group score is 0. H3 asks whether PyPhi reports that same cut as the cheapest one. H6 says this is special to the four states, not to every learner-on state.

The six other tight-cell zeros, and any other cuts that also score 0, are post hoc if they appear. Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
