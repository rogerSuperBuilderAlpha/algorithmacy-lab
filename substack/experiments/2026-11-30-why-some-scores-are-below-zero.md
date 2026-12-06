# Why some scores are below zero

*When the learner is already on, some whole-group scores came out negative. That is not something the theory defines. We asked where the minus comes from.*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. Last time, at a state where L is on and everyone else is off, the whole-group score was below zero for some vote-count pairs (for example −0.162124 for (2,1) and −0.178687 for (3,1)) and exactly zero for others. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware. IIT 4.0 does not define a negative value; we report what PyPhi returns.

From a different system we already knew that PyPhi's formula has no floor: the score of a cut is the smaller of a backward-looking piece and a forward-looking piece, and each piece can go negative if the cut makes the current state more likely, not less. We wrote down six predictions first (commit `bf2ccfec`) and asked whether that same formula accounts for these scores. The riskier guess was that only the backward-looking piece would be negative, because the learner turns on from the past.

## What we found

Five predictions held and the risky one failed. The sanity check (a stored negative score reproduced) passed.

- **The same no-floor formula accounts for the minus.** In all six negative cases, the whole-group score equals the smaller of the two pieces, and that piece equals how much weight this state carries times a log ratio of the chance of this state with the links intact versus with a cut. For (2,1) in the first setup, that product is 0.7289999999999999 × log2(0.7289999999999999 / 0.8504999999999999) = −0.16212407515427057. The cut makes this state more likely, so the ratio is less than one and the score goes negative.
- **Both pieces are negative, not only the backward-looking one.** The risky guess failed in every case. Which piece is smaller depends on the setup: the forward-looking piece in one, the backward-looking piece in the other.
- **Most cuts do not go negative.** Only 2 of the 1,061 possible cuts are negative in each of those six cases. PyPhi reports the most negative one. The three pairs that scored zero at the same state have no negative cuts at all.
- **Turn the learner off and the minus goes away.** At the matching state with L off, the same three pairs score zero or a small positive number.

After seeing the numbers (not predicted), and not tested: for a given vote-count pair the log ratio is the same in both setups and on both sides; only the weight on this state changes, and that is what flips which piece is smaller.

Limits: two setups, one state with the learner on, one error rate (0.1), six vote-count pairs.

## The code

- Study: [org_frontier/studies/learner_on_negative_phi/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/learner_on_negative_phi)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/learner_on_negative_phi/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/learner_on_negative_phi/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/learner_on_negative_phi/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
