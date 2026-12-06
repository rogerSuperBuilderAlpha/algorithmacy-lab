# The backward-looking zero is a next-state fact

*Last time, cutting only the links into the learner scored 0 at every state where the learner was already on, on both the forward-looking side and the backward-looking side. We already knew why the forward-looking side is 0: those links only feed the learner, and once it is on they no longer change its next state. Why is the backward-looking side also 0?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

The backward-looking score does not compare the full list of chances for previous states. It uses one number: the chance of the current state in the next-state list that starts from a chosen "specified" past state. We wrote down five predictions first (commit `a2ab442a`). Two of them failed, and this post says so.

## What we found

The sanity check (the stored score, the known cut, a zero at the original state, and the published next-state chance of that state) passed.

- **When the learner is on, cutting the links in does not change the next-state list starting from that state.** That held at all 60 such states, with a difference of 0. This is the same fact that already explained the forward-looking zero.
- **The chance that this state follows itself therefore also stays the same.** That is just one entry in that unchanged list, and it held at all 60 states.
- **The past state PyPhi starts from is not always the current state.** That prediction failed. It matched at only 12 of the 60 states where the learner is on — two in each network (00001 and 11111). In the "and" networks, the other two on-states point at each other: 10001 starts from 01111, and 01111 starts from 10001.
- **The full list of chances for previous states is not what keeps the score at zero.** That prediction also failed. The list is unchanged at 6 of the 60 on-states (01111 and 11111 in each "and" network) and changes at the other 54, including the original state 00001, where the difference is 0.22314396887159593.
- **When the learner is off, the next-state list does change.** That contrast held at all 54 such states.

For the pair (2, 1) in the "and" setup, at 00001 the next-state list is unchanged, the chance that this state follows itself stays 0.7289999999999999, and the score is 0, even though the list of previous-state chances changes.

A note after the fact, not one of the five predictions: at every on-state, the past state PyPhi starts from also has the learner on. The number it actually uses is the chance of the current state in the next-state list that starts from that past state, and that number also stays the same after the cut. That is why the backward-looking score remains 0 even when the starting point is not the current state.

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. Only this one cut was scored.

## The code

- Study: [org_frontier/studies/why_incoming_zero_cause/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/why_incoming_zero_cause)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_incoming_zero_cause/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_incoming_zero_cause/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/why_incoming_zero_cause/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
