# The learner rule on other vote counts

*We found why two vote counts gave the same score. Does that explanation work for other pairs of vote counts?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number: the first applies while L is off, the second once L is on. Last time we found that the second number only matters if the cut PyPhi chooses severs the link from L to S. This time we tried that on two new families: (2,1), (2,2), (2,3), and (1,2), (1,1), (1,3). In the "equal" pairs, (2,2) and (1,1), the number never changes, so S never looks at L at all. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

Our predictions, written down first (commit `8a6d2a75`): the idea carries over to the (2,x) pairs, and, because the L-to-S link is not a real link for an equal pair, cutting it never changes a score. We also guessed, riskily, that PyPhi would still cut that link in every equal-pair case.

## What we found

Three predictions held and one failed. The sanity check (PyPhi matches the stored scores in all 12 cells we analysed) passed.

- **The idea carries over.** In the five (2,x) cells where PyPhi found a cut, the (2,1) and (2,3) scores are equal exactly when neither chosen cut cuts the L-to-S link. They are equal in one cell (0.025461) and different in the other four, where the (2,3) cut goes through that link.
- **Partitions that leave the link alone score the same** for all three pairs in all 12 cells (323 of 1,061 partitions each time).
- **For equal pairs the link never changes a score:** in every cell, partitions that differ only in that link have identical scores.
- **The risky guess failed.** The equal pair's chosen cut goes through that link in 5 cells, misses it in 4, and in 3 cells PyPhi finds no cut at all.

After seeing the numbers (not predicted): the (2,3) score is negative in six of seven cells (for example −0.019342), and the (2,2) score is zero in six of seven. We don't know why. In the (1,x) family, (1,2) against (1,3) simply repeats what we found last time.

The first run crashed on a case where PyPhi finds no cut. I had by then seen two cells of output. I changed the code to record such cases and leave them out of two of the predictions, and re-ran. That handling was not in the predictions.

Limits: one error rate (0.1), one state per case, and every state we looked at has L off. The case where L is on, and the second number is used even without a cut, is not tested.

## The code

- Study: [org_frontier/studies/quota_ls_rule_other_pairs/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/quota_ls_rule_other_pairs)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/quota_ls_rule_other_pairs/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/quota_ls_rule_other_pairs/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/quota_ls_rule_other_pairs/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
