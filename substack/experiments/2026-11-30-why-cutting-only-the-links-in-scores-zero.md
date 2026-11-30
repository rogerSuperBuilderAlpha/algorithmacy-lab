# Why cutting only the links in scores zero

*Last time, cutting only the links into the learner scored exactly 0, because after that cut the two probabilities in the log ratio were equal. Why does that cut leave them equal, when cutting the links out does not?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. At a state where L is on and everyone else is off, two ways of isolating the learner had the same below-zero score, and a third way — cutting only the links *into* the learner — scored 0. After that third cut, the probability assigned to this state before the cut equaled the probability after the cut, so the log ratio was 0. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down four predictions first (commit `a433e46e`). The riskier one was about the learner's own rule: once L is on, its next state does not depend on what the others are doing, so the links into L have nothing left to do.

## What we found

All four predictions held. The sanity check (the stored score, the known cut, and a zero score for the incoming-only cut) passed.

- **The zero is in the whole list, not just one entry.** For the incoming-only cut, the full list of before-the-cut probabilities equals the full list of after-the-cut probabilities, on both the backward-looking side and the forward-looking side. The difference is 0. For the outgoing-only cut, those two lists differ.
- **Once the learner is on, the others do not change its next state.** In every network we used, when L is already on, the probability that L stays on is the same no matter what S and the three parties are doing.
- **When the learner is off, the others do matter.** In the same networks, when L is off, that probability does change with the others. The links into L are not idle in general. They are idle only once L is already on.

After seeing the numbers (not predicted): when L is already on, it stays on with probability 1 in all 16 settings of the other units. When L is off, it turns on or stays off with probability 1 or 0, depending on the others.

Limits: two setups, one state for the cut scores, one error rate (0.1), three vote-count pairs. The learner's rule was checked at all 32 input states of each of those six networks.

## The code

- Study: [org_frontier/studies/incoming_cut_zero/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/incoming_cut_zero)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/incoming_cut_zero/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/incoming_cut_zero/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/incoming_cut_zero/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
