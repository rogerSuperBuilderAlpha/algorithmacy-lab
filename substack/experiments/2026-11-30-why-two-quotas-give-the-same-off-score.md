# Why two quotas give the same score when the learner is off

*When the learner is off, cutting only the links into it scores a small positive number. In both setups we have been using, that number is the same for the pairs (3, 1) and (3, 2), at every off-state. Why?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. The first number in the pair is the count S uses while L is off; the second is the count it uses once L is on. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We already knew the off-state scores matched. We wrote down five predictions about why (commit `e89ceea7`). The risky one was that the backward-looking lists would match too, even though the second number in the pair can matter when L is on.

## What we found

All five predictions held. The sanity check (the stored score, the known cut, a zero at the original on-state, and the published off-score at 00000) passed.

- **When the learner is off, the two networks are the same in the next-state table.** All 16 rows of the table that start with L off are identical for (3, 1) and (3, 2). That is because the second count is used only while L is on.
- **The next-state lists therefore match**, both before and after cutting the links in, at every off-state — 2 states in each "and" network and 16 in each "or" network.
- **The scores match**, as we already knew, at every one of those states.
- **The backward-looking lists match too.** That was the risky prediction, and it held, with a difference of 0.
- **Changing the first count does change the score.** The pair (2, 1) differs from both (3, 1) and (3, 2) at every off-state. In the "and" setup, at 00000 the scores are 0.011352526476231807 for (2, 1) and 0.00677516898441911 for (3, 1) and (3, 2).

A note after the fact: the 16 rows that start with L on are not the same for (3, 1) and (3, 2). Every one of them differs. So the backward-looking lists still match even though those rows, which a backward look can use, are different. Why they do not change the list is left open.

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. Only this one cut was scored, and only at off-states.

## The code

- Study: [org_frontier/studies/why_l0_incoming_match/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/why_l0_incoming_match)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_l0_incoming_match/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_l0_incoming_match/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/why_l0_incoming_match/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
