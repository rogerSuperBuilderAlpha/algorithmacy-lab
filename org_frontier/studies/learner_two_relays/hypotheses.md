# Does a longer relay chain change the published learner-mediator results?

Fixed before this study's computation (Nov 30, 2026). A new coordination-over-time question after `mediator_also_learns`.

## Gap

The published `noisy_readers` model has a mediator S, three parties, and a unanimous latch learner L, with no relays between them. Separate work on `two_relays` put two flip-prone relays in the loop between S and the parties, but had no learner, and found that a second relay multiplies the whole-group score by 1 − q. `three_relays` was pre-registered and then stopped on a failed control, so there is no scored three-relay result. The open question is whether the published learner-mediator results still hold when the parties hear S only through a two-relay chain.

The new network has seven people: S, three parties, two relays B1 and B2, and L. L is the published unanimous latch. S uses the first vote-count when L is off and the second when L is on, with the same misread chance r = 0.1 as in `noisy_readers`. B1 copies S and flips it with chance q = 0.1; B2 copies B1 and flips it with the same chance. The parties hear B2, not S, and still read only L, with the same AND/OR rule and flip chance e as in the published six networks. In the tight "and" cell with e = 0.0, the parties turn on only when L is already on, so starting from everyone off the learner should never turn on. In the loose "or" cell, the parties can turn on from the relay even when L is off, so L should be able to turn on along that path.

Only the whole-group score is computed (no pair or single-person scores), so this study does not ask whether the whole outscores every pair.

## What I did before writing this (disclosure, not blind)

I read the FINDINGS of `noisy_readers`, `two_relays`, `three_relays`, `second_latch_learner`, and `mediator_also_learns`, and the `two_relays` backlog item that asked whether the 1 − q step repeats at three relays. I also recomputed the published five-node whole-group scores at 00000 and 00001 in all six published cells, to remind myself that those L = 1 scores are all below zero and that the tight-cell all-off scores are 0. I timed a dummy seven-node whole-group score (about 1.3 seconds) only to check that scoring reachable states is feasible if we do not also score every pair. I have not built or scored the two-relay-plus-learner TPM.

## Model

Six networks, matching the published cells: pairs (2, 1), (3, 1), (3, 2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. Nodes are S, P1, P2, P3, B1, B2, L in that order. L next is 1 if L is already on or if S = 1 and all three parties are on; otherwise 0. B1 next is 1 with probability 1 − q if S is on, and q if S is off, with q = 0.1. B2 next is 1 with probability 1 − q if B1 is on, and q if B1 is off. S uses the first vote-count of the pair when L is off and the second when L is on, with misread chance r = 0.1. The parties hear B2 and read only L, with the published AND/OR rule and flip chance e.

The forward path from everyone-off is the set of states that can be reached from 0000000 by walking the TPM along every next state that has positive probability. A state is PyPhi-buildable if PyPhi will build a full-group subsystem there. For each PyPhi-buildable state, only the whole-group φ is computed with `sia`. "≤ 0" means whole-group φ is at most 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; and the published five-node (2,1) "and" e = 0.0 network at state 00001, where `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9, the MIP cut string is the published two-way cut `0000100001000010000111110`, incoming-only φ is 0 to 1e-12, and at 00000 incoming-only φ recovers the published 0.011352526476231807 to 1e-12. Those controls use the published five-node model, not the new seven-node TPM.

## Outcomes

- H1: in all three "and" e = 0.0 networks, no state on the forward path from 0000000 has L = 1. Motivated by the parties turning on only when L is already on, while L turns on only when all three parties are on.
- H2: in all three "or" e = 0.5 networks, at least one state on the forward path from 0000000 has L = 1. Motivated by the parties being able to turn on from the relay when L is off, after which S and all three parties can be on together.
- H3: in all six networks, at least one PyPhi-buildable state has L = 1. Motivated by the latch having itself as a predecessor once it is on, including in the tight cell where those states may sit off the forward path (as in `second_latch_learner` and `mediator_also_learns`).
- H4: at every PyPhi-buildable state with L = 1, the whole-group φ is ≤ 0. Motivated by the published five-node L = 1 scores in all six cells being below zero; I expect a longer chain not to flip that sign, but I have no exact formula for the new scores.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc, including the exact whole-group scores, how they compare with the published five-node scores, and whether the 1 − q step from `two_relays` appears here.
