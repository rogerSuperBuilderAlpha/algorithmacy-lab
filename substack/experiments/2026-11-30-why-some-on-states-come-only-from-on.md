# Why some on-states come only from on

*Last time we saw that, at some states where the learner is on, the previous-state list puts all of its weight on previous states where the learner was already on. Why can't those states have come from an off-state?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down three predictions first (commit `1e496f20`). All three held.

## What we found

The sanity check (the stored score, the known cut, a zero at the original on-state, and the published off-score at 00000) passed.

- **The learner can turn on from only one off-state.** That off-state is 11110: S and all three parties are on, and the learner is off. In all six networks, P(L next = 1) is 1 at that state and 0 at the other 15 off-states.
- **A current on-state puts all of its weight on previous on-states exactly when 11110 cannot produce it.** That held at all 60 on-states.
- **In the "and" setup, that happens at 01111 and 11111**, and not at 00001 or 10001, as predicted. At (2, 1), 11110 produces 00001 with chance 0.027999999999999803 and 10001 with chance 0.9720000000000002. At (3, 1) and (3, 2) those chances are 0.2709999999999999 and 0.7290000000000001.

In the "or" setup the pattern is reversed, which we did not predict as a numbered outcome: 14 of 16 on-states have all their weight on previous on-states, and the two that can come from 11110 are 01111 and 11111, with the same chances as above.

The state 11110 is not itself a reachable state in the "and" setup. The chances above were read from the next-state list started at 11110, using a PyPhi option that asks for that list without requiring 11110 to be a long-run state.

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. This does not yet explain why 11110 points at opposite states in the two setups.

## The code

- Study: [org_frontier/studies/why_on_mass_is_one/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/why_on_mass_is_one)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_on_mass_is_one/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_on_mass_is_one/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/why_on_mass_is_one/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
