# Why the one off-state points opposite ways

*Last time we saw that the learner can turn on from only one off-state, 11110, and that this state produces 00001 and 10001 in the "and" setup but 01111 and 11111 in the "or" setup, with the same chances in both. Why the opposite landing spots?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. The parties themselves are readers of the learner: AND-readers in one setup, OR-readers in the other. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down four predictions first (commit `7279d15e`). All four held.

## What we found

The sanity check (the stored score, the known cut, a zero at the original on-state, and the published off-score at 00000) passed.

- **In the "and" setup, each party turns off.** At 11110, S is on and the learner is off, and the AND-readers see a flipped-off learner with certainty (the flip chance is 0). Each party's chance of being on next is 0.
- **In the "or" setup, each party stays on.** S is already on, and an OR-reader stays on when S is on. Each party's chance of being on next is 1.
- **So the next-state list from 11110 lands entirely on two states in each setup.** In "and", all of the weight is on 00001 and 10001 (parties off, learner on). In "or", all of the weight is on 01111 and 11111 (parties on, learner on). The mass on every other state is 0.
- **S does the same thing in both setups.** For a given vote-count pair, P(S next = 1 | 11110) is identical in "and" and in "or": 0.9720000000000002 for (2, 1), and 0.7290000000000001 for (3, 1) and (3, 2). That is why the two chances match, and why they equal the published chances of 10001 in "and" and of 11111 in "or".

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. Only the 11110 starting state was scored.

## The code

- Study: [org_frontier/studies/why_11110_points_opposite/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/why_11110_points_opposite)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_11110_points_opposite/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_11110_points_opposite/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/why_11110_points_opposite/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
