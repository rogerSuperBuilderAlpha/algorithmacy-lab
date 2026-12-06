# Does a learner that can forget change the published noisy-readers results?

Fixed before this study's computation (Nov 30, 2026). A new coordination-over-time question after `mediator_also_learns`.

## Gap

In the published `noisy_readers` model, the latch learner L turns on when the mediator S and all three parties are on, and then stays on forever. A cut of only the links into L then scores 0 once L is already on, and at those same on-states the whole-group score goes below zero. A separate study, `forgetful_learner`, already let a learner forget, but in the earlier `learning_coordinator` model (parties copy S; they do not read L through noise), where four of five predictions failed and forgetting only lowered the whole-group score. The question left open is whether those published noisy-readers results change when the same unanimous learner can decay back to off.

The network is the published five-person one: S, three parties, and L. L now turns on, or stays on, only with probability 1 − f when it is already on or when S and all three parties are on; otherwise it is off. The rest of the model is unchanged: S uses the first vote-count when L is off and the second when L is on; the parties still read only L, with the same AND/OR rule and flip chance e. Two forgetting rates are tested, f = 0.1 and f = 0.5, in each of the six published cells. A run at f = 0 is used only as a control, and must recover the published scores.

Once L is already on, its next state is 1 with probability 1 − f no matter what the incoming links do, so cutting only those links should still score 0. Because the update is no longer a perfect latch, the published whole-group score at the usual L-on state should change. And because L can decay, the path that starts from everyone off should be able to visit an on-state and later return to an off-state, at least in the loose cell where L can turn on in the first place.

## What I did before writing this (disclosure, not blind)

I read the FINDINGS of `incoming_cut_zero`, `noisy_readers`, `forgetful_learner`, `second_latch_learner`, and `mediator_also_learns`. I also recomputed the published five-node whole-group scores at 00000 and 00001 in all six cells (at f = 0): the three tight-cell all-off scores are 0, the three loose-cell all-off scores are positive, and all six L-on scores are below zero, including −0.16212407515427057 at (2, 1) "and" e = 0.0 state 00001. I have not built or scored a forgetful `noisy_readers` TPM.

## Model

Twelve networks: the published six cells — pairs (2, 1), (3, 1), (3, 2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1 — each at f = 0.1 and at f = 0.5. Nodes are S, P1, P2, P3, L in that order. L next is 1 with probability 1 − f if L is already on or if S = 1 and all three parties are on; otherwise 0. S and the parties follow the published `noisy_readers` rules exactly.

The forward path from everyone-off is the set of states reachable from 00000 by walking the TPM along every next state with positive probability. A state is PyPhi-buildable if PyPhi will build a full-group subsystem there. For each PyPhi-buildable state the whole-group φ is computed with `sia`, and so is the score of the incoming-only cut into L (the directed partition that severs every edge into L and no other edge). "Scores 0" means absolute value ≤ 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; and the published five-node (2,1) "and" e = 0.0 network at f = 0, where at state 00001 `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9, the MIP cut string is the published two-way cut `0000100001000010000111110`, incoming-only φ is 0 to 1e-12, and at 00000 incoming-only φ recovers the published 0.011352526476231807 to 1e-12.

## Outcomes

- H1: at every PyPhi-buildable state with L = 1, in all twelve networks, cutting only the links into L scores 0. Motivated by L's next state being 1 with probability 1 − f whenever L is already on, with or without the incoming links.
- H2: in all six cells, at both f = 0.1 and f = 0.5, the whole-group φ at state 00001 differs from the stored f = 0 value at that same cell by more than 1e-9. Motivated by forgetting changing L's update, so the published L-on score should not be reproduced.
- H3: in all three "or" e = 0.5 networks, at both forgetting rates, the forward path from 00000 contains at least one L = 1 state, and at least one of those on-states has a positive-probability next state with L = 0. Motivated by L being able to turn on in the loose cell, and then being able to decay.
- H4: in all three "and" e = 0.0 networks, at both forgetting rates, no state on the forward path from 00000 has L = 1. Motivated by the same tight-cell fact as in `mediator_also_learns`: the parties turn on only when L is already on, so L never turns on from everyone off, and forgetting does not create a new way for it to turn on.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc, including whether the L-on whole-group score moves toward zero as f rises, and the exact scores at 00000 and 00001.
