# Why do the backward-looking lists still match when the learner is off?

Fixed before this study's computation (Nov 30, 2026). Follow-up to item 1 of `why_l0_incoming_match/BACKLOG.md`.

## Gap

`why_l0_incoming_match` found that (3,1) and (3,2) have identical L = 0 TPM rows, identical next-state lists at every reachable L = 0 state, and — unexpectedly — identical 32-slot cause repertoires at those states, intact and after the incoming-only cut. A post-hoc check in that study found that all 16 L = 1 TPM rows differ between (3,1) and (3,2) in both cells (the smallest difference was 0.026999999999999913). The open question is why those differing L = 1 rows do not change the backward-looking list when the current state has L = 0.

L's next-state rule does not use either quota: it stays on if it is already on, and otherwise turns on only if S is on and all three parties are on. When L is already on, P(L next = 1) is 1 for every setting of the others (published in `incoming_cut_zero`). So a current state with L = 0 cannot have come from a previous state with L = 1. That would put mass 0 on every previous L = 1 state in the cause repertoire, and only the identical L = 0 TPM rows would remain.

## What I did before writing this (disclosure, not blind)

I read the published results of `why_l0_incoming_match`, including the post-hoc L = 1 TPM-row differences and the finding that L = 0 cause repertoires match (diff 0). I read the published latch fact from `incoming_cut_zero` (when L = 1, P(L next = 1) = 1.0 in all 16 settings). I have not measured the mass that any cause repertoire places on previous states with L = 1, and I have not compared (3,1) and (3,2) cause repertoires at L = 1 states.

## Model

Exactly the six published networks from `why_l0_incoming_match`: pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. Every reachable state of each network is scored.

For each reachable state, the full 32-slot cause repertoire is recorded, intact and after `apply_cut` of the incoming-only partition `0000100001000010000100000`. The mass on previous states with L = 1 is the sum of the 16 entries whose previous state has L = 1 (in the C-order flatten over (S, P1, P2, P3, L), those are the odd-index entries). "Zero mass" means that sum is ≤ 1e-12. "Differs" for two repertoires means maximum absolute difference > 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12 at that same on-state; and at 00000 in that same network, incoming-only φ recovers the published 0.011352526476231807 to 1e-12.

## Outcomes

- H1: at every reachable L = 0 state, in all six networks, the intact cause repertoire has zero mass on previous states with L = 1. Motivated by the latch: those previous states never produce L = 0.
- H2: the same is true after the incoming-only cut.
- H3: at every reachable L = 1 state, in all six networks, the intact cause repertoire has mass strictly greater than 1e-12 on previous states with L = 1. Motivated by the same latch: a current L = 1 state can have come from a previous L = 1 state, because the learner stays on.
- H4 (risky): at every reachable L = 1 state, the intact cause repertoire of (3,1) differs from that of (3,2). Motivated by H3 together with the published fact that all 16 L = 1 TPM rows differ. This is the contrast that would show those differing rows do matter once previous L = 1 states carry mass.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
