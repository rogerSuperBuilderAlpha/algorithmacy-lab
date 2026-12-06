# Is the specified cause state just the most likely previous state?

Fixed before this study's computation (Nov 30, 2026). Follow-up to item 3 of `why_incoming_zero_cause/BACKLOG.md`.

## Gap

`why_incoming_zero_cause` found that the specified cause state equals the current state at only 12 of the 60 reachable L = 1 states (00001 and 11111 in each of the six networks). In the "and" networks, the other two L = 1 states point at each other: 10001 has specified cause 01111, and 01111 has specified cause 10001. In the "or" networks, 14 of 16 L = 1 states have a specified cause other than the current state (seven point at 00001 and seven at 01111). At every L = 1 current state, the specified cause also has L = 1. The open question is why those particular states are the ones PyPhi starts from.

In IIT 4.0, the specified cause state is the previous state that maximizes intrinsic information. If the unconstrained cause distribution is uniform, that is the same as picking the previous state with the most mass in the intact cause repertoire — the most likely previous state given the current state.

## What I did before writing this (disclosure, not blind)

I read the published results of `why_incoming_zero_cause` (the specified cause at every reachable state of the six networks, and the 12 / 60 count). At the already-published control cell ((2,1) "and" e = 0.0, state 00001) only, I had already seen that the intact cause repertoire's largest entry is at 00001, which is also the specified cause state, and that the unconstrained cause repertoire is uniform (every entry 0.03125). I have not inspected the cause-repertoire mode at any other state, or in the other five networks.

## Model

Exactly the six published networks from `why_incoming_zero_cause`: pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. Every reachable state of each network is scored (L = 1 and L = 0).

For each reachable state:

- The specified cause state is read from `system_intrinsic_information`.
- The intact 32-slot cause repertoire is recorded, and its unique maximizing state (the unique index of maximum mass, or a tie) is recorded.
- The unconstrained cause repertoire is recorded, and whether it is uniform (maximum absolute difference from 1/32 ≤ 1e-12) is recorded.

"The most likely previous state" means the unique maximizer of the intact cause repertoire. If two or more previous states share the maximum mass (difference ≤ 1e-12), that state is a tie, not a unique maximizer.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12; the specified cause state is the published 00001; and the intact cause repertoire's unique maximizer at that state is 00001.

## Outcomes

- H1: at every reachable state, the unconstrained cause repertoire is uniform (every entry 1/32, maximum absolute difference ≤ 1e-12). Motivated by the control cell.
- H2: at every reachable L = 1 state, the specified cause state equals the unique most likely previous state in the intact cause repertoire. Motivated by IIT 4.0 (specified = max intrinsic information) together with H1.
- H3: at every reachable L = 0 state, the specified cause state also equals the unique most likely previous state in the intact cause repertoire. Same mechanism, now on the off-states, where it was not the original question.
- H4: there is no tie for the most likely previous state at any reachable state of these six networks.

If H2 holds, the "and" swap (10001 ↔ 01111) and the "or" clustering (most on-states pointing at 00001 or 01111) are just statements about which previous state is most likely. Why those states are the most likely is then a further question.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
