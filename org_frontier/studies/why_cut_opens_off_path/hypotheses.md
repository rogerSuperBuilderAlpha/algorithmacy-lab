# Why does the incoming-only cut open an off-path in "or" but not at "and" 01111 and 11111?

Fixed before this study's computation (Nov 30, 2026). Follow-up to item 1 of `why_cut_on_lists_hold/BACKLOG.md` and item 1 of `why_11110_points_opposite/BACKLOG.md`.

## Gap

`why_cut_on_lists_hold` found that the previous-state list is unchanged by the incoming-only cut exactly when the after-the-cut cause mass on previous L = 1 states is 1.0. That happens at 01111 and 11111 in each of the three "and" networks (6 states). In every "or" on-state the after-the-cut mass is never 1.0, even at the 14 of 16 on-states per pair whose *intact* mass is 1.0, so the cut brings some previous off-state into the list. The open question is why the cut can open that off-path in "or" and not at "and" 01111 and 11111.

The incoming-only cut severs only the links into L. S and the parties do not use those links, so their next-state chances at a given input should be unchanged by the cut. In the "and" e = 0.0 setup, the published reader rule says that when L is off, each party sees a flipped-off learner with certainty (`seen = 0`), so P(party next = 1) = S × 0 = 0 from every L = 0 input. Current states 01111 and 11111 have all three parties on, so no L = 0 previous state should be able to produce them, with or without the cut, and the after-the-cut mass on previous on-states should stay 1.0. In the "or" e = 0.5 setup, parties can be on next from L = 0 inputs (at 11110, each party's chance is 1, as published in `why_11110_points_opposite`). The published drop from intact mass 1.0 to after-the-cut mass below 1.0 at 14 of 16 "or" on-states means that, after the cut, some L = 0 input can produce a current on-state that 11110 itself could not produce when the links were intact. So after the cut, every reachable "or" on-state should have a positive chance of coming from at least one previous off-state.

## What I did before writing this (disclosure, not blind)

I read the published FINDINGS of `why_cut_on_lists_hold` (after-the-cut mass is 1.0 only at the six "and" states 01111 and 11111; never in "or") and of `why_11110_points_opposite` (at 11110, each party turns off in "and" e = 0.0 and stays on in "or" e = 0.5). I have not compared party next-state chances at the other 15 L = 0 inputs, and I have not read after-the-cut next-state lists started from L = 0 inputs.

## Model

Exactly the six published networks from `why_cut_on_lists_hold`: pairs (2, 1), (3, 1), (3, 2) in "and" e = 0.0 and in "or" e = 0.5, r = 0.1. For each of the 16 input states with L = 0, the full next-state (effect) repertoire is recorded, intact and after `apply_cut` of the incoming-only partition `0000100001000010000100000`. Some L = 0 inputs are unreachable, so those lists are read from one intact subsystem and one incoming-cut subsystem started at the reachable state 00001, with `mechanism_state` set to each input, as in `why_cut_on_lists_hold`. Party next-state chances are the marginals of that list. For each reachable L = 1 current state, the after-the-cut cause mass on previous L = 1 states is recorded as in `why_cut_on_lists_hold`. "Zero" means ≤ 1e-12. "Exactly 1.0" means absolute difference from 1 ≤ 1e-12. "Identical" means maximum absolute difference ≤ 1e-12.

Controls (a gate; the run stops as written, writes the failure, and scores nothing if they fail): the repo's C1 gate; at (2,1) "and" e = 0.0 state 00001, `sia` recovers the stored whole-group φ −0.16212407515427057 to 1e-9 and the MIP cut string is the published two-way cut `0000100001000010000111110`; `evaluate_partition` on the incoming-only cut recovers system φ = 0 to 1e-12 at that same on-state; and at 00000 in that same network, incoming-only φ recovers the published 0.011352526476231807 to 1e-12.

## Outcomes

- H1: in all six networks, for every one of the 16 input states with L = 0, each of the three parties has the same P(next = 1) after the incoming-only cut as it does intact. Motivated by the parties not using the links into L.
- H2: in all three "and" e = 0.0 networks, for every one of the 16 input states with L = 0, each of the three parties has P(next = 1) equal to 0, both intact and after the cut. Motivated by the AND-reader rule at L = 0, e = 0: `seen = 0`, so `S * seen = 0`, together with H1.
- H3: in all three "and" e = 0.0 networks, after the cut, the next-state list started from every L = 0 input puts mass 0 on 01111 and on 11111, and at those two reachable current states the after-the-cut cause mass on previous L = 1 states is exactly 1.0. Motivated by H2: those current states have the parties on, and no L = 0 input can turn a party on.
- H4: in all three "or" e = 0.5 networks, after the cut, every reachable L = 1 current state has a positive chance of coming from at least one L = 0 input, and the after-the-cut cause mass on previous L = 1 states is not exactly 1.0. Motivated by parties being able to stay on from L = 0 inputs in "or", together with the published drop from intact mass 1.0 to after-the-cut mass below 1.0 at 14 of 16 on-states, which means the cut lets some off-state produce a current on-state.

Scored as written. A refuted outcome is reported as refuted. Anything else computed afterwards is labelled post hoc.
