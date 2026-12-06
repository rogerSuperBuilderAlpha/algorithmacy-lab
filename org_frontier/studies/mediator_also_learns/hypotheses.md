# Does giving the mediator its own memory change the published learner-mediator results?

Fixed before this study's computation (Nov 30, 2026). A new coordination-over-time question after `second_latch_learner`.

## Gap

In the published `noisy_readers` model, only one person has memory: the latch learner L, which turns on when the mediator S and all three parties are on, and then stays on. S itself has no memory. `second_latch_learner` added a second, easier-to-trigger learner on the party side. The question left open is whether the published results change when the mediator itself also learns: S gets its own latch, and the original unanimous learner is kept.

The new network has six people: S, three parties, L, and SM. L is the published unanimous latch. SM is the mediator's own latch: it turns on whenever S is on, and then stays on. S uses the first vote-count when both latches are off and the second when either is on. The parties still read only L, with the same AND/OR rule and the same flip chance as in the published six networks. L can turn on only when S is on, which also turns SM on, and neither forgets, so a state with L on and SM off should not appear on the forward path that starts from everyone off. A state with SM on and L off should be reachable, because S can be on without all three parties. Each latch should still make an incoming-only cut score 0 once that latch is already on. Giving the mediator its own memory should not, by itself, make the whole group strictly stronger than every pair and every single person.

## What I did before writing this (disclosure, not blind)

I read the published FINDINGS of `incoming_cut_zero`, `learner_readers`, `noisy_learner`, and `second_latch_learner`. In `second_latch_learner`, the prediction that L1-on L2-off states would be absent was refuted when "reachable" meant "PyPhi will build a full-group subsystem," because some of those states have themselves as predecessors even though they cannot be reached from everyone-off. This study therefore states H1 on the forward path from everyone-off, and uses PyPhi-buildable states for the scored cuts and whole-vs-parts comparisons. The scoring method (count a state only if PyPhi will build a full-group subsystem there; turn off `VALIDATE_SUBSYSTEM_STATES` only while scoring 1- and 2-node subsets) is taken from that study's disclosed fix and is written into `run.py` before this run. I have not built or scored the mediator-latch TPM.

## Model

Six networks, matching the published cells: pairs (2, 1), (3, 1), (3, 2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. Nodes are S, P1, P2, P3, L, SM in that order. L next is 1 if L is already on or if S = 1 and all three parties are on; otherwise 0. SM next is 1 if SM is already on or if S is on; otherwise 0. S uses the first vote-count of the pair when both latches are off, and the second when either is on, with the same misread chance r = 0.1 as in `noisy_readers`. The parties read only L, with the published AND/OR rule and flip chance e.

The forward path from everyone-off is the set of states that can be reached from 000000 by walking the TPM along every next state that has positive probability. A state is PyPhi-buildable if PyPhi will build a full-group subsystem there. For each PyPhi-buildable state, the whole-group φ is computed with `sia`, and so is the φ of every 1-node and every 2-node subsystem (21 subsets). "The whole is not bigger" means whole-group φ is less than or equal to the largest of those 21 subset scores (difference of at most 1e-12 counts as equal). Cutting only the links into L means the directed partition that severs every edge into L and no other edge; likewise for SM. "Scores 0" means absolute value ≤ 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; and the published five-node (2,1) "and" e = 0.0 network at state 00001, where `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9, the MIP cut string is the published two-way cut `0000100001000010000111110`, incoming-only φ is 0 to 1e-12, and at 00000 incoming-only φ recovers the published 0.011352526476231807 to 1e-12. Those controls use the published five-node model, not the new six-node TPM.

## Outcomes

- H1: in all six networks, no state on the forward path from 000000 has L = 1 and SM = 0. Motivated by L turning on only when S is on, which also turns SM on, and by neither latch forgetting.
- H2: in all six networks, at least one PyPhi-buildable state has SM = 1 and L = 0. Motivated by S being able to be on without all three parties, after which SM stays on.
- H3: at every PyPhi-buildable state with L = 1, cutting only the links into L scores 0. Motivated by the published incoming-cut zero for a latch that is already on; L's update rule is the published latch.
- H4: at every PyPhi-buildable state with SM = 1, cutting only the links into SM scores 0. Motivated by SM also being a latch: once it is on, it stays on with or without the links into it.
- H5: at every PyPhi-buildable state of every network, the whole-group φ is less than or equal to the strongest 1-node or 2-node subset. Motivated by the published one-learner finding and by `second_latch_learner`, where a second latch did not make the whole strictly bigger than every pair and every single; giving the mediator its own memory should not by itself change that.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc, including how many PyPhi-buildable states have L = 1 and SM = 0, and whether those states lie off the forward path from everyone-off.
