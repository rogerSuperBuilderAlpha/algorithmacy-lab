# Why do some on-states put all of their weight on previous on-states?

Fixed before this study's computation (Nov 30, 2026). Follow-up to item 1 of `why_l0_cause_still_matches/BACKLOG.md`.

## Gap

`why_l0_cause_still_matches` found that, at some reachable L = 1 states, the intact cause repertoire puts mass exactly 1.0 on previous states with L = 1. In the "and" cell that happened at 01111 and 11111 for all three pairs. In the "or" cell the masses ranged up to 1.0, so some "or" on-states do this too. The open question is why those current states cannot have come from a previous state with L = 0.

L turns on from L = 0 only when S is on and all three parties are on (the latch rule, published in `noisy_readers` and used in `incoming_cut_zero`). That previous state is 11110. A post-hoc note in `incoming_cut_zero` also found that, when L = 0, P(L next = 1) is either 0 or 1, never in between. So a current on-state should have mass 1.0 on previous on-states exactly when 11110 cannot produce that current state.

## What I did before writing this (disclosure, not blind)

I read the published FINDINGS of `why_l0_cause_still_matches` and `incoming_cut_zero`, including the "and" featured masses (1.0 at 01111 and 11111; strictly less at 00001 and 10001) and the post-hoc fact that P(L next = 1) is 0 or 1 at every L = 0 input. I read the latch rule in `noisy_readers`. I have not listed every "or" state whose mass is 1.0, and I have not read P(current | 11110) or any other single TPM-row entry for a full current state.

## Model

Exactly the six published networks from `why_l0_cause_still_matches`: pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. Every reachable L = 1 state of each network is scored.

For each network, the 16 TPM rows with L = 0 are recorded, specifically P(L next = 1) at each of those inputs. For each reachable L = 1 current state, P(current | 11110) is the current state's entry in the intact next-state (effect) repertoire started from 11110, and the intact cause-repertoire mass on previous L = 1 states is recorded as in `why_l0_cause_still_matches`. "Zero" means ≤ 1e-12. "Exactly 1.0" means absolute difference from 1 ≤ 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12 at that same on-state; and at 00000 in that same network, incoming-only φ recovers the published 0.011352526476231807 to 1e-12.

## Outcomes

- H1: in all six networks, among the 16 TPM rows with L = 0, P(L next = 1) equals 1 at 11110 and equals 0 at the other 15. Motivated by the latch rule, which does not use the vote-count pair or the "and"/"or" error.
- H2: at every reachable L = 1 state, in all six networks, the intact cause mass on previous L = 1 states is exactly 1.0 if and only if P(current | 11110) is 0. Motivated by H1: 11110 is the only L = 0 previous state that can turn the learner on, so it is the only such state that can produce a current on-state.
- H3: the published "and" cases fit H2: P(current | 11110) is 0 at 01111 and at 11111, and is strictly greater than 0 at 00001 and at 10001, in all three "and" networks. This restates the published masses as a next-state fact.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
