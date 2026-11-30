# Which other tight-cell learner-on states also score exactly 0?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `why_allon_zero` and `learner_two_relays`, backlog item 2 of `why_allon_zero`.

## Gap

`learner_two_relays` found that, in each tight seven-person cell, 10 of the 16 learner-on states have whole-group φ exactly 0. Four of those are the named states where the mediator and all three parties are on: 1111001, 1111101, 1111011, and 1111111 (bits in order S, P1, P2, P3, B1, B2, L). The other six were not named. `why_allon_zero` confirmed those four and explained them, and left the other six unnamed. This study tries to name them in advance, by a simple pattern, and then scores every tight learner-on state.

## What I did before writing this (disclosure, not blind)

I read the published counts (10 of 16 tight, 4 of 64 loose) and the four named states. I have read the published model rule: when the learner is already on, it stays on; in a tight cell the parties copy the second relay. I have not listed the six unnamed states, and I have not scored any tight learner-on state except the four already published.

## Model

Exactly the `learner_two_relays` seven-person network, only the three tight cells (pairs (2,1), (3,1), (3,2) with "and" e = 0.0). Every buildable 7-bit state with L = 1 is scored for whole-group φ (up to 16 such states in each tight cell, including the four named ones). "Exactly 0" means maximum absolute difference from 0 is ≤ 1e-12. A state that PyPhi will not build is recorded as unbuildable and is not scored; it does not count for or against the hypotheses below.

The pattern being tested: a tight learner-on state scores exactly 0 when all three parties are unanimous (all on, or all off), and scores something other than 0 when the parties disagree.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; the published five-person (2,1) "and" e = 0.0 state 00001 control from `learner_two_relays` (whole-group φ = −0.16212407515427057 to 1e-9, MIP `0000100001000010000111110`, incoming-only φ = 0 to 1e-12); and at the seven-person tight (2,1) "and" e = 0.0 state 1111111, whole-group φ recovers 0.0 to 1e-12.

## Outcomes

- H1 (confirmation): in all three tight cells, the four named states 1111001, 1111101, 1111011, and 1111111 still have whole-group φ exactly 0, if they are buildable.
- H2: in all three tight cells, every buildable learner-on state in which all three parties are off (0000xx1, with B1 and B2 free) has whole-group φ exactly 0.
- H3: in all three tight cells, every buildable learner-on state in which the mediator is off and all three parties are on (0111xx1, with B1 and B2 free) has whole-group φ exactly 0.
- H4 (risky): in all three tight cells, no other buildable learner-on state has whole-group φ exactly 0. In other words, when the three parties are not unanimous, the whole-group score is not exactly 0.
- H5: the set of tight learner-on states that score exactly 0 is the same in all three tight cells.

If H1–H4 hold, the reading is that the extra tight zeros are the unanimous-parties states that were not already named. If H4 is refuted, the extra zeros do not line up with that pattern, and the actual list is reported as post hoc. Scored as written. A refuted outcome is reported as refuted.
