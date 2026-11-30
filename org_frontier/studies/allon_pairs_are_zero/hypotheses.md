# At everyone-on, does every pair also score exactly 0?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `seven_chain_vs_parts`, backlog item 1.

## Gap

`seven_chain_vs_parts` found that, at state 1111111 (everyone on) in all six seven-person cells, the whole group scores exactly 0 and every single person also scores exactly 0. That is a tie, not a case where some person outscores the whole group. This study asks whether every pair also scores exactly 0 at that same state, so the tie would cover the pairs as well as the single people.

## What I did before writing this (disclosure, not blind)

I read the published `seven_chain_vs_parts` findings: at 1111111 in all six cells, whole-group φ is 0.0 and every single-person score is 0.0, with the reported largest part being S at 0.0 by iteration order. I have not scored any pair at 1111111, and I have not looked up pair scores at the other featured states.

## Model

Exactly the `learner_two_relays` seven-person network and the same six cells (pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5). Only state 1111111 is scored, in all six cells.

At each cell, if PyPhi will build the full-group subsystem, compute whole-group φ, φ for every single person, and φ for every pair (7 singles and 21 pairs). "Exactly 0" means maximum absolute difference from 0 is ≤ 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; the published five-person (2,1) "and" e = 0.0 state 00001 control from `learner_two_relays` (whole-group φ = −0.16212407515427057 to 1e-9, MIP `0000100001000010000111110`, incoming-only φ = 0 to 1e-12); and at the seven-person tight (2,1) "and" e = 0.0 state 1111111, whole-group φ recovers 0.0 to 1e-12.

## Outcomes

- H1: in all six cells at 1111111, every one of the 21 pairs scores exactly 0.
- H2 (confirmation): in all six cells at 1111111, whole-group φ is exactly 0.
- H3 (confirmation): in all six cells at 1111111, every single person scores exactly 0.
- H4: H1 holds in both the tight cells and the loose cells (no cell fails H1).
- H5: PyPhi can build the full-group subsystem at 1111111 in all six cells.

If H1–H3 hold, the reading is that at everyone-on the whole group, every pair, and every single person all score 0, so the group still does not hang together, and the tie is broader than the single people alone. Anything not named above is post hoc. Scored as written. A refuted outcome is reported as refuted.
