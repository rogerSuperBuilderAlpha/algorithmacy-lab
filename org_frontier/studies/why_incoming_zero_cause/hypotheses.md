# Why is the backward-looking score also 0 after the incoming-only cut?

Fixed before this study's computation (Nov 30, 2026). Follow-up to `incoming_zero_other_states`, backlog item 1, and the open cause-side question in `incoming_cut_zero`.

## Gap

`incoming_cut_zero` and `incoming_zero_other_states` found that, at every reachable state with L = 1 in the six published networks, the incoming-only isolation of L scores system φ = 0, and that on the cause side (as well as the effect side) the GID number at the specified state is the same before and after the cut. The effect-side account is already in place: those links only feed L, and when L is already on, L's next state does not use them. A finer cause-side account was left open.

In IIT 4.0, the cause-side GID number is not a comparison of the full 32-slot list of chances for previous states. It is one number: the forward cause probability of the current state, given the specified cause state. That number is the chance of the current state in the next-state (effect) repertoire that starts from the specified cause state.

## What I did before writing this (disclosure, not blind)

I read the published results of `incoming_cut_zero` and `incoming_zero_other_states` (incoming-only φ = 0 at all 60 reachable L = 1 states; cause-side and effect-side forward_at_state = partitioned_at_state; when L = 1, P(L_{t+1} = 1) does not depend on the others). I inspected PyPhi's `forward_cause_probability` (it is the current state's entry in the effect repertoire started from the specified cause state). At the already-published control cell ((2,1) "and" e = 0.0, state 00001) only, I looked at three objects I had not published: the specified cause state is 00001, the same as the current state; the full 32-slot next-state repertoire from 00001 is identical after the incoming-only cut (maximum absolute difference 0); and the full 32-slot cause repertoire (the distribution over previous states) is not identical (maximum absolute difference 0.22314396887159593). I have not inspected those objects at any other state, or in the other five networks.

## Model

Exactly the `noisy_readers` model and the six published networks from `incoming_zero_other_states`: pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. Every reachable state of each network is scored.

For each reachable state:

- The specified cause state is read from `system_intrinsic_information`.
- The full next-state (effect) repertoire of the whole group is recorded, intact and after `apply_cut` of the incoming-only partition `0000100001000010000100000`.
- The forward cause probability of the current state is recorded, intact and after that cut.
- The full 32-slot cause repertoire (distribution over previous states) is recorded, intact and after that cut.

"Identical" for vectors means maximum absolute difference ≤ 1e-12. "Identical" for scalars means absolute difference ≤ 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12; and in that same cell, the intact forward cause probability equals the already-published cause-side forward_at_state 0.7289999999999999 to 1e-12.

## Outcomes

- H1: at every reachable L = 1 state, the specified cause state equals the current state. Motivated by the control cell; risky elsewhere.
- H2: at every reachable L = 1 state, the full next-state repertoire starting from that state is identical after the incoming-only cut. Motivated by the published latch fact: those links only feed L, and when L is already on, L's next state does not use them, so no unit's next state should change.
- H3: at every reachable L = 1 state, the forward cause probability of the current state is identical after the incoming-only cut. This is the number the cause-side GID score uses. If H1 and H2 both hold, H3 should follow, because that number is the current state's entry in the next-state repertoire that starts from the specified cause state.
- H4: at every reachable L = 1 state, the full 32-slot cause repertoire (the distribution over previous states) is not identical after the incoming-only cut (maximum absolute difference > 1e-12). Motivated by the control cell; if this holds, the cause-side zero is not "the list of previous-state chances is unchanged."
- H5 (contrast): at every reachable L = 0 state, the full next-state repertoire starting from that state is not identical after the incoming-only cut.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
