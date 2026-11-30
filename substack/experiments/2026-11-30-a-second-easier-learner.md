# A second, easier-to-trigger learner

*The published networks have one learner that turns on when everyone agrees, and then stays on. That single memory bit is enough to switch the mediator's vote-count, and the whole group does not outscore the learner on its own. What if we add a second learner that turns on more easily, as soon as a majority agrees?*

## The setup

A mediator S needs a certain number of yes votes from three parties. Two learners can change that number once either of them is on. The first learner turns on when S and all three parties are on, and then stays on. The second turns on when S and at least two parties are on, and then stays on. The parties still read only the first learner: AND-readers in one setup, OR-readers in the other. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down five predictions first (commit `bbfc1c3e`). Four held. One failed.

## What we found

The sanity check (the stored five-node score, the known cut, a zero at the original on-state, and the published off-score at 00000) passed.

- **States with only the first learner on do show up, which we did not predict.** We had said that the first learner can turn on only when all three parties are on, which should also turn the second learner on, so a state with the first on and the second off should never appear. PyPhi will analyze 4 such states in each "and" network and 16 in each "or" network. That prediction failed. After the run we checked the path from everyone-off: none of those states can be reached that way, because the moment the first learner turns on, the second turns on too. PyPhi still analyzes them because they can persist once you are already there. That check was not a prediction.
- **States with only the second learner on do appear, as predicted.** There are 2 of them in each "and" network and 16 in each "or" network. A majority can happen without everyone agreeing, and the second learner then stays on.
- **Cutting only the links into a learner still scores 0 once that learner is on.** That held for the first learner in every on-state (8 per "and" network, 32 per "or" network) and for the second learner in every on-state (6 per "and" network, 32 per "or" network).
- **The whole group is never stronger than every pair and every single person.** At every reachable state of all six networks, the whole-group score is less than or equal to the strongest one-person or two-person score. In the (2, 1) "and" network at all-off, the whole scores 0 and a single person scores 1.0. At the all-on state, the whole scores 0 and the strongest small group scores 0.0057823642090458855.

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. The parties read only the first learner.

## The code

- Study: [org_frontier/studies/second_latch_learner/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/second_latch_learner)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/second_latch_learner/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/second_latch_learner/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/second_latch_learner/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
