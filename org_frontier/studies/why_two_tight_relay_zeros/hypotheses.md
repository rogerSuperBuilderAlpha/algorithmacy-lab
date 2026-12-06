# Why two tight-network zeros with the mediator on and the parties off score 0, and the other two do not

Fixed before this study's computation (Nov 30, 2026). Follow-up to `tight_other_zeros`.

## Gap

`tight_other_zeros` found that, in each of the three tight seven-person networks, ten of the sixteen learner-on states the tool could analyse score exactly 0. Four of those were already named in `why_allon_zero`. Of the other six, two have the mediator on and all three parties off: 1000011 and 1000111 (bits in order S, P1, P2, P3, B1, B2, L). The other two states with the mediator on and the parties off, 1000001 and 1000101, score below 0. That earlier study did not explain why those two are 0 and the other two are not.

`why_allon_zero` found that, at the four states where the mediator and all three parties are on, the cheapest cut is the incoming-only isolation of the learner, scoring exactly 0, with matching before-and-after probability lists. At the contrast state 0000001, that same incoming-only cut still scores 0, but a cheaper cut is found, so the whole-group score is below 0.

This study asks whether that same difference explains the four mediator-on, parties-off, learner-on states in the tight networks: whether the incoming-only isolation of the learner scores 0 in all four, is the cheapest cut at the two zeros, and is not the cheapest cut at the two states that score below 0.

## What I did before writing this (disclosure, not blind)

I read the published `tight_other_zeros` and `why_allon_zero` findings, including the ten tight zeros, the scores of 1000001 and 1000101 in each tight cell, the incoming-only result at the four named all-on states, and the contrast at 0000001. I have not looked up the cheapest-cut strings at 1000011, 1000111, 1000001, or 1000101, and I have not scored the incoming-only cut at those four states.

## Model

Exactly the `learner_two_relays` seven-person network: mediator S, parties P1 P2 P3, relays B1 B2, learner L, q = 0.1, r = 0.1. Only the three tight cells are scored: pairs (2,1), (3,1), and (3,2), each with "and" e = 0.0. Only the four states 1000011, 1000111, 1000001, and 1000101 are scored in the new run.

For each of those 12 cell-and-state cases:

- Whole-group score and the cheapest-cut string are computed with `sia`.
- The incoming-only isolation of L is the 7×7 cut matrix that blocks every link into L and leaves every other link in place. Written as a 49-character string, that cut is `0000001000000100000010000001000000100000010000000`. It is scored with `evaluate_partition`.
- The full forward and partitioned probability lists on both the cause side and the effect side are recorded for that cut.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; and the published five-person (2,1) "and" e = 0.0 state 00001 control from `learner_two_relays` (whole-group φ = −0.16212407515427057 to 1e-9, MIP `0000100001000010000111110`, incoming-only φ = 0 to 1e-12).

Vectors are compared with maximum absolute difference. "Exactly 0" and "identical" mean that difference is ≤ 1e-12. "Below 0" means the whole-group score is strictly less than −1e-12. Cut strings are the flattened 0/1 cut matrix, row-major, as in `why_the_cuts_tie`. Published confirmation scores are compared to 1e-9.

## Outcomes

- H1 (confirmation of the two published tight zeros, scored on a fresh `sia`): in all three tight cells, whole-group φ is exactly 0 at 1000011 and at 1000111.
- H2 (confirmation of the two published tight non-zeros, scored on a fresh `sia`): in all three tight cells, whole-group φ is below 0 at 1000001 and at 1000101. The published scores are recovered to 1e-9: tight (2,1) both states −0.1313205008749591; tight (3,1) both states −0.14473647884749347; tight (3,2) both states −0.01566731956185397.
- H3: in all 12 cases, the incoming-only isolation of L scores exactly 0.
- H4 (risky): in all three tight cells, at 1000011 and at 1000111, the cheapest-cut string is that incoming-only isolation of L.
- H5 (risky): in all three tight cells, at 1000001 and at 1000101, the cheapest-cut string is not that incoming-only isolation of L.

If H1–H5 hold, the reading is the same as in `why_allon_zero`: the free incoming-only cut is available in all four states, and it is the cheapest cut at the two zeros, so those scores are 0; at the other two states a cheaper cut is found, so the score is below 0. This study does not try to name that cheaper cut in advance. H3 asks whether the incoming-only cut is free even at the two states that score below 0. If H3 fails at those two states, the difference is not just a cheaper competing cut.

Any other cuts that also score 0, and the identity of the cheaper cuts at 1000001 and 1000101, are post hoc if they appear. Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
