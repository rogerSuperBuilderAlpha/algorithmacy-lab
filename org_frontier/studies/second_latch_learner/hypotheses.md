# Does a second, easier-to-trigger learner change the published learner-mediator results?

Fixed before this study's computation (Nov 30, 2026). A new coordination-over-time question after closing the incoming-cut / negative-score thread in `why_cut_opens_off_path`.

## Gap

In the published `noisy_readers` model, one latch learner L turns on when the mediator S and all three parties are on, and then stays on. That single memory bit is enough to switch S's vote-count, to make an incoming-only cut score 0 once the learner is on, and to make two vote-count pairs that share the first count match whenever the learner is off. In those same networks the learner is often the strongest unit on its own, and the whole group does not outscore it. The open question is whether those results survive a second learner that is easier to trigger.

The new network has six people: S, three parties, L1, and L2. L1 is the published unanimous latch (it turns on when S and all three parties are on, and then stays on). L2 is a majority latch (it turns on when S is on and at least two parties are on, and then stays on). S uses the first vote-count when both learners are off and the second when either is on. The parties still read only L1, with the same AND/OR rule and the same flip chance as in the published six networks. L1 can turn on only when L2 also turns on, and neither forgets, so a state with L1 on and L2 off should be unreachable. A state with L2 on and L1 off should be reachable, because a majority can happen without unanimity. Each learner is still a latch, so cutting only the links into that learner should still score 0 whenever that learner is already on. A second latch on a looser agree rule should not, by itself, make the whole group strictly stronger than every pair and every single person.

## What I did before writing this (disclosure, not blind)

I read the published FINDINGS of `incoming_cut_zero` (incoming-only φ is 0 whenever L is on), of `why_l0_incoming_match` ((3,1) and (3,2) match at every L = 0 state), and of `learner_readers` and `noisy_learner` (the learner is often the strongest unit alone; the whole group does not outscore it). I timed a dummy six-node `sia` on an unrelated random TPM (about 0.15 seconds) only to check that scoring reachable states is feasible. I have not built or scored the two-learner TPM.

## Model

Six networks, matching the published cells: pairs (2, 1), (3, 1), (3, 2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. Nodes are S, P1, P2, P3, L1, L2 in that order. L1 next is 1 if L1 is already on or if S = 1 and all three parties are on; otherwise 0. L2 next is 1 if L2 is already on or if S = 1 and at least two parties are on; otherwise 0. S uses the first vote-count of the pair when both learners are off, and the second when either is on, with the same misread chance r = 0.1 as in `noisy_readers`. The parties read only L1, with the published AND/OR rule and flip chance e. Every reachable state of each network is scored.

For each reachable state, the whole-group φ is computed with `sia`, and so is the φ of every 1-node and every 2-node subsystem (21 subsets). "The whole is not bigger" means whole-group φ is less than or equal to the largest of those 21 subset scores (difference of at most 1e-12 counts as equal). Cutting only the links into L1 means the directed partition that severs every edge into L1 and no other edge; likewise for L2. "Scores 0" means absolute value ≤ 1e-12. A state is classified by (L1, L2).

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; and the published five-node (2,1) "and" e = 0.0 network at state 00001, where `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9, the MIP cut string is the published two-way cut `0000100001000010000111110`, incoming-only φ is 0 to 1e-12, and at 00000 incoming-only φ recovers the published 0.011352526476231807 to 1e-12. Those controls use the published five-node model, not the new six-node TPM.

## Outcomes

- H1: in all six networks, no reachable state has L1 = 1 and L2 = 0. Motivated by L1 turning on only when S and all three parties are on, which also turns L2 on, and by neither learner forgetting.
- H2: in all six networks, at least one reachable state has L2 = 1 and L1 = 0. Motivated by a majority being possible without unanimity, after which L2 stays on.
- H3: at every reachable state with L1 = 1, cutting only the links into L1 scores 0. Motivated by the published incoming-cut zero for a latch that is already on; L1's update rule is the published latch.
- H4: at every reachable state with L2 = 1, cutting only the links into L2 scores 0. Motivated by L2 also being a latch: once it is on, it stays on with or without the links into it.
- H5: at every reachable state of every network, the whole-group φ is less than or equal to the strongest 1-node or 2-node subset. Motivated by the published one-learner finding that the learner is often strongest alone and the whole group does not outscore it; a second latch on a looser agree rule should not by itself make the whole strictly bigger than every pair and every single.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc, including whether (3, 1) and (3, 2) still match at states where both learners are off.
