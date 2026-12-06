# Why the two cuts cost the same

*Last time, two different ways of isolating the learner had exactly the same score. Was that a coincidence in the final number, or are the two cuts doing the same work?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. At a state where L is on and everyone else is off, the whole-group score was below zero for some vote-count pairs. Only two of the 1,061 possible cuts went negative, and they had exactly the same score. One severs every link between the learner and the others, in both directions. The other severs only the links *from* the learner, including the link from L to the mediator, and leaves the links into the learner intact. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down four predictions first (commit `7b2c4613`). The question was whether those two cuts have the same score because every piece of the backward-looking and forward-looking computation matches, and whether cutting only the links *into* the learner is a different computation.

## What we found

All four predictions held. The sanity check (the stored score and the known cut reproduced, and both named cuts recovered that same score) passed.

- **The two negative cuts are the same computation.** In all six cases, the backward-looking piece and the forward-looking piece each match exactly: the same "how much this state stands out" factor, the same probability before the cut, and the same probability after the cut. The difference is 0 in every comparison.
- **Cutting only the links into the learner is a different computation.** That one-way cut does not match the two-way cut: the after-the-cut probabilities differ, and its score is not the same as the two-way score.

For the pair (2, 1) in the "and" setup, both negative cuts have score −0.16212407515427057, from 0.7289999999999999 × log2(0.7289999999999999 / 0.8504999999999999) on the forward-looking side.

After seeing the numbers (not predicted): in every case, cutting only the links into the learner scores exactly 0. Its before-the-cut probability and its "how much this state stands out" factor match the two-way cut. Only the after-the-cut probability changes, and it changes so that it equals the before-the-cut probability. That is why the log ratio is 0 and the score is 0. The below-zero score appears only when the learner's outgoing links are cut, which raises the after-the-cut probability.

Limits: two setups, one state with the learner on, one error rate (0.1), three vote-count pairs.

## The code

- Study: [org_frontier/studies/why_the_cuts_tie/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/why_the_cuts_tie)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_the_cuts_tie/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_the_cuts_tie/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/why_the_cuts_tie/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
