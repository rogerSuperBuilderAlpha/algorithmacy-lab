# The zero holds whenever the learner is on

*Last time, cutting only the links into the learner scored 0 at one state where the learner was on, because once it is on those links no longer change its next state. Does that zero hold at every state where the learner is on?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. We already knew that, in six networks, once L is on it stays on with probability 1 no matter what the others are doing. We had scored the "links in only" cut at just one such state. Here we score that same cut at every reachable state of those six networks. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down three predictions first (commit `ee8bad20`). The contrast was that the same cut would not be zero at every state where the learner is off.

## What we found

All three predictions held. The sanity check (the stored score, the known cut, and a zero score at the original state) passed.

- **Whenever the learner is on, the cut scores 0.** That is 4 such states in each of the three "and" networks and 16 in each of the three "or" networks — 60 states in all. At each of them, the before-the-cut and after-the-cut probabilities at that state are equal, on both the backward-looking side and the forward-looking side.
- **Whenever the learner is off, the same cut does not score 0.** In every network, every reachable state with L off has a small positive score. In the "and" setup that is 2 states per network; in the "or" setup, all 16 states with L off.

For the pair (2, 1) in the "and" setup, the cut scores 0 at 00001 and at the other three reachable states where L is on, and scores 0.011352526476231807 at 00000, where L is off.

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. Only this one cut was scored at the other states.

## The code

- Study: [org_frontier/studies/incoming_zero_other_states/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/incoming_zero_other_states)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/incoming_zero_other_states/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/incoming_zero_other_states/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/incoming_zero_other_states/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
