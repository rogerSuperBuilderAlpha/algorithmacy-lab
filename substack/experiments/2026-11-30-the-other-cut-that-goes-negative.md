# The other cut that goes negative

*When the learner is on, only two of the 1,061 possible cuts had a negative score. We knew the one PyPhi chose. What was the other one?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. Last time, at a state where L is on and everyone else is off, the whole-group score was below zero for some vote-count pairs, and only two cuts went negative. The cut PyPhi chose severs every link between the learner and the others, in both directions. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down five predictions first (commit `14e9be4f`). The riskier guess was that the other negative cut would be the one-way cut we had already seen when the score was zero: only the links *into* the learner are severed, and the link from L to S is left alone.

## What we found

Four predictions held and the risky one failed. The sanity check (the stored score and the known cut reproduced) passed.

- **The other negative cut also isolates the learner**, and it is the same cut in all six cases we ran.
- **It is not the "links in only" cut.** The risky guess failed. The other negative cut severs only the learner's *outgoing* links, including the link from L to the mediator, and leaves the links into the learner intact.
- **Only those two cuts go negative**, as previously recorded.

After seeing the numbers (not predicted), and not tested: in every case this one-way cut has exactly the same score as the full two-way cut PyPhi chose. Cutting the links into the learner, on top of cutting the learner's outgoing links, does not change the score at this state.

Limits: two setups, one state with the learner on, one error rate (0.1), three vote-count pairs.

## The code

- Study: [org_frontier/studies/second_negative_cut/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/second_negative_cut)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/second_negative_cut/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/second_negative_cut/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/second_negative_cut/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
