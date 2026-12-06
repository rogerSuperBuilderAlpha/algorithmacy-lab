# Why the cut opens an off-path

*Last time we saw that cutting only the links into the learner leaves the list of earlier on-states unchanged at two "and" states, 01111 and 11111, but changes it at every "or" on-state, because after the cut some earlier off-state enters the list. Why does the cut open that off-path in one setup and not the other?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. The parties themselves are readers of the learner: AND-readers in one setup, OR-readers in the other. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down four predictions first (commit `b785f119`). All four held.

## What we found

The sanity check (the stored score, the known cut, a zero at the original on-state, and the published off-score at 00000) passed.

- **The cut does not change what the parties do next.** In all six networks, for every off-state of the learner, each party's chance of being on next is the same after the cut as it was before. The parties do not use the links into the learner.
- **In the "and" setup, the parties turn off from every off-state.** When the learner is off and the flip chance is 0, each AND-reader sees a flipped-off learner with certainty, so each party's chance of being on next is 0, from all 16 off-states, with or without the cut.
- **So 01111 and 11111 still cannot come from an off-state.** Those two current states have all three parties on. After the cut, every off-state still puts chance 0 on both of them, and the after-the-cut list still puts all of its weight on earlier on-states. That held in all three "and" networks.
- **In the "or" setup, every on-state has an off-path after the cut.** Parties can stay on from off-states in this setup, and after the cut every reachable on-state has a positive chance of coming from at least one off-state. The after-the-cut weight on earlier on-states is never all of it (in the (2, 1) network it ranges from 0.7999999999999998 to 0.9655172413793104). That held in all 48 "or" on-states.

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. Only the incoming-only cut was scored.

## The code

- Study: [org_frontier/studies/why_cut_opens_off_path/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/why_cut_opens_off_path)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_cut_opens_off_path/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_cut_opens_off_path/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/why_cut_opens_off_path/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
