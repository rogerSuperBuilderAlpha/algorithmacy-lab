# Why is the previous-state list unchanged at some on-states after the incoming-only cut?

Fixed before this study's computation (Nov 30, 2026). Follow-up to item 3 of `why_l0_cause_still_matches/BACKLOG.md` and the leftover from `why_incoming_zero_cause` H4.

## Gap

`why_incoming_zero_cause` found that the full 32-slot cause repertoire is unchanged by the incoming-only cut at 6 of 60 reachable L = 1 states: 01111 and 11111 in each of the three "and" networks (difference 0). It differs at the other 54, including every "or" on-state. `why_l0_cause_still_matches` found that those same six "and" states put mass 1.0 on previous L = 1 states, both intact and after the cut, and that some "or" on-states also have intact mass 1.0 (the "or" masses ranged up to 1.0) even though their cause lists do change. So mass 1.0 on previous on-states, by itself, does not keep the list the same. The open question is what does.

When L is already on, P(L next = 1) is 1 for every setting of the others, with or without the links into L (published in `incoming_cut_zero` and `why_incoming_zero_cause`). S and the parties do not use those links. So every TPM row with L = 1 should be unchanged by the incoming-only cut. If a current on-state also has after-the-cut mass 1.0 on previous on-states, the list only uses those unchanged rows, and should itself be unchanged. If the after-the-cut mass is not 1.0, some off-row is in use after the cut, and those rows do change, so the lists should differ.

## What I did before writing this (disclosure, not blind)

I read the published FINDINGS of `why_incoming_zero_cause` (the lists match at exactly the six "and" states 01111 and 11111; they differ at all 48 "or" on-states) and of `why_l0_cause_still_matches` (those six states have intact and after-the-cut mass 1.0; the "or" intact masses range up to 1.0). I have not compared L = 1 TPM rows before and after the cut, and I have not made a complete list of which states have after-the-cut mass 1.0.

## Model

Exactly the six published networks from `why_l0_cause_still_matches`: pairs (2,1), (3,1), (3,2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. Every reachable L = 1 state of each network is scored.

For each of the 16 input states with L = 1, the full next-state (effect) repertoire is recorded, intact and after `apply_cut` of the incoming-only partition `0000100001000010000100000`. "Identical" means maximum absolute difference ≤ 1e-12. For each reachable L = 1 current state, the intact and after-the-cut cause repertoires and their masses on previous L = 1 states are recorded as in `why_l0_cause_still_matches`. "Exactly 1.0" means absolute difference from 1 ≤ 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12 at that same on-state; and at 00000 in that same network, incoming-only φ recovers the published 0.011352526476231807 to 1e-12.

## Outcomes

- H1: in all six networks, for every one of the 16 input states with L = 1, the full next-state repertoire is identical after the incoming-only cut. Motivated by the latch: from L = 1, L stays on with or without the links into L, and S and the parties do not use those links.
- H2: at every reachable L = 1 state where the after-the-cut cause mass on previous L = 1 states is exactly 1.0, the intact and after-the-cut cause repertoires are identical. Motivated by H1: that list only uses previous on-states, and those TPM rows do not change.
- H3: at every reachable L = 1 state where the after-the-cut cause mass on previous L = 1 states is not exactly 1.0, the two cause repertoires differ. Motivated by the incoming-only cut changing the off-rows, which are in use when that mass is not 1.0.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
