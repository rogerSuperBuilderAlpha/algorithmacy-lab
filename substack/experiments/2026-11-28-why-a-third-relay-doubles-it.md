# Why a third relay doubles the score

*A sanity check failed by exactly a factor of two. Now we know why, and we used the answer to predict a fourth relay.*

## The setup

A mediator S reads three parties and passes its answer through a chain of relays, B1 to Bk, which feed the parties again. The mediator needs just one yes vote (the "or" rule), with no reading error. With zero, one and two relays the whole-group score was 3, 1 and 1. With three relays it was 2. An earlier study ([A check that was wrong](2026-11-28-a-check-that-was-wrong.md)) showed that the 2 is right and our expectation was wrong; this one asks why it happens. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we found

Our predictions were written down first (commit `47738762`). Four held and one failed. The sanity check (the stored scores for 0, 1 and 2 relays) passed.

- **Every cut scores exactly the number of real links it cuts.** In the all-off state, across all 70,845 cuts for one, two and three relays, there were no exceptions. (We had already seen this for one and two relays before writing the predictions, so that part was not blind.)
- **PyPhi picks the cut with the fewest cut links per cut-matrix entry.** That rule gives 3, 1, 1, 2 for zero to three relays. We had fitted it to those stored values, so that was not a test.
- **Four relays: the rule said 2, and PyPhi gave 2.0.** The chosen cut cuts 2 real links and has 36 cut-matrix entries, as predicted. This was a fresh prediction.
- **Why three relays doubles it:** the best one-link cut covers 3, 6, 9, 12 entries for zero to three relays, and the best two-link cut covers 6, 10, 16, 26. A two-link cut wins once its size is more than double the one-link cut's. That first happens at three relays (26 against 24), so the score goes from 1 to 2.
- **One prediction failed.** I predicted the best one-link cut would cover 15 entries with four relays (a steady rise of 3). It covers 16. The doubling test still came out as predicted: 36 against 32.

After seeing the numbers (not predicted): the one-link size rises by 3 each time up to three relays and by 4 at the fourth. We did not look into why. A five-relay run of the rule was started and stopped, so we claim nothing for five.

## Limits

Only the all-off state, the "or" rule with one vote, and no reading error. The explanation is a match between a rule and PyPhi for zero to four relays, not a proof for any number.

## The code

- Study: [org_frontier/studies/relay_cut_edges/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/relay_cut_edges)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/relay_cut_edges/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/relay_cut_edges/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/relay_cut_edges/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
