# Does the seven-person group with two relays ever outscore every pair and every single person?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `learner_two_relays`, backlog item 1.

## Gap

`learner_two_relays` scored only the whole seven-person group. In the published five-person networks, and in later studies that added a second learner or a mediator that also learns, the whole group never outscored every pair and every single person. This study asks whether that still holds when the parties hear the mediator only through two flip-prone relays, at a few featured states.

## What I did before writing this (disclosure, not blind)

I read the published `learner_two_relays` whole-group scores at 0000000 and 0000001, and the post-hoc fact that 1111111 is one of the learner-on states with whole-group φ exactly 0. I have not scored any pair or single-person subsystem in the seven-person network.

## Model

Exactly the `learner_two_relays` seven-person network and the same six cells (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5). Featured states, written in order S, P1, P2, P3, B1, B2, L: 0000000 (everyone off), 0000001 (only the learner on), and 1111111 (everyone on). That is 18 cell-and-state cases.

At each case, if PyPhi will build the full-group subsystem, compute whole-group φ and φ for every pair and every single person (21 pairs and 7 singles). "The whole outscores every part" means whole-group φ is strictly greater than every pair score and every single-person score (difference > 1e-12). A state that PyPhi will not build is recorded as unbuildable and is not scored; it does not count for or against H1 or H2.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; the published five-person (2,1) "and" e = 0.0 state 00001 control from `learner_two_relays` (whole-group φ = −0.16212407515427057 to 1e-9, MIP `0000100001000010000111110`, incoming-only φ = 0 to 1e-12); and at the seven-person tight (2,1) "and" e = 0.0 states 0000000 and 0000001, whole-group φ recovers 0.0 and −0.1313205008749592 to 1e-9.

## Outcomes

- H1: in every buildable featured case, the whole group does not strictly outscore every pair and every single person.
- H2 (risky): in every buildable case at state 0000001, some pair or some single person has a score strictly greater than the whole group (not only a tie).
- H3: PyPhi can build the full-group subsystem at all 18 featured cases.
- H4 (confirmation of published tight-cell all-off scores): at 0000000 in each of the three tight cells, whole-group φ is exactly 0.
- H5 (confirmation of one published zero): at 1111111 in all six cells, whole-group φ is exactly 0.

Pair and single-person scores, and which part is largest, are reported. Anything not named above is post hoc. Scored as written. A refuted outcome is reported as refuted.
