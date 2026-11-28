# Do ties between states related by a renaming ever matter? Predictions

Fixed before the full run of this study.

## Gap
`lockstep_four_parties` BACKLOG item 2 asks for the condition under which a four-party commit binds under every tie
choice. All 640 such commits (114 renaming classes) have some renaming symmetry. `lockstep_tie_choices` showed the
tie sits on the cause side. A natural reason for the pattern: if the tied states are carried into one another by a
renaming of the parties that leaves the commit h unchanged, the whole system looks the same whichever one PyPhi picks,
so the tie cannot change Φ. If no renaming does that, the tie can matter.

## Family
Same as `lockstep_four_parties`: four parties copy S, S' = h(P1..P4); one commit per renaming class that binds under
some tie choice (676 classes: 114 bind under every tie choice, 562 under some but not every; counted from
`lockstep_four_parties/results/results.json`, no Φ re-run; `run.py --quick`). For each class, every reachable state
and every (cause state, effect state) tie choice is scored with PyPhi's SIA (pin `b78d0e342`). The renamings that
leave h unchanged act on states by permuting the four party coordinates (S fixed); tie choices are grouped into
orbits under them.

Definitions fixed now: a tie choice is a (cause state, effect state) pair among the tied ones at a reachable state.
A state has "symmetric ties" if its tied choices form a single orbit; a class has symmetric ties if every reachable
state does. A "violation" is two tie choices in the same orbit whose Φ differ by more than 1e-9.

Disclosure of what I have seen: the aggregate results of `lockstep_four_parties` and `lockstep_tie_choices`; and a
single debug run of this scorer on the class of four-party AND (rep 1: group of 24 renamings, 15 tied choices in 4
orbits at each of two states, 1 choice at two states, 0 violations). I have not looked at any other class.

## Predictions
- H1: the class counts are 676, 114 and 562.
- H2: across all 676 classes, all reachable states and all tie choices there are 0 violations (tie choices in the same
  orbit always give the same Φ).
- H3: all 562 classes that bind under some but not every tie choice have, at some reachable state, tied choices in at
  least two orbits (562 of 562).
- H4: at least 60% of the 114 classes that bind under every tie choice have symmetric ties.
- H5: scoring one choice per orbit instead of every choice cuts the total number of (state, choice) scorings over the
  676 classes by at least 30%.
