# The past state is the most likely previous state

*Last time we saw that the past state PyPhi starts from, when it computes the backward-looking score, is not always the current state. It matched at only 12 of the 60 states where the learner is on. What rule picks that past state?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down four predictions first (commit `1e4bcfb4`). The main one was that the past state PyPhi starts from is simply the most likely previous state — the one with the most mass in the list of chances for previous states. Two of the four predictions failed, and this post says so.

## What we found

The sanity check (the stored score, the known cut, a zero at the original state, and the published past state at that state being the unique most likely previous state) passed.

- **The starting list, with no current state in view, is always even.** That held at all 114 reachable states: each of the 32 previous states has chance 1/32.
- **When the learner is on, the past state is the unique most likely previous state.** That held at all 60 such states. In the "and" setup, 10001 points at 01111 because 01111 is the most likely previous state, and 01111 points at 10001 for the same reason.
- **When the learner is off, that is not always true.** That prediction failed. It held at 50 of the 54 off-states. It failed at the other 4, because there was no unique most likely previous state.
- **Ties do happen.** That prediction also failed. There is a tie at 4 of the 114 states, all of them off-states. In each "and" network, at 00000, the previous states 00000 and 10000 tie. In the (2, 1) "or" network, at 11110, three previous states tie (10110, 11010, and 11100).

For the pair (2, 1) in the "and" setup, at 00001 the most likely previous state is 00001 itself, with mass 0.7091439688715964, and that is the past state PyPhi starts from.

A note after the fact, not one of the four predictions: at each of the four ties, the past state PyPhi starts from is one of the tied states. There is no state in these six networks where it picks a previous state that is not among the most likely ones.

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. This does not yet explain why those particular previous states have the most mass.

## The code

- Study: [org_frontier/studies/specified_cause_mode/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/specified_cause_mode)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/specified_cause_mode/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/specified_cause_mode/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/specified_cause_mode/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
