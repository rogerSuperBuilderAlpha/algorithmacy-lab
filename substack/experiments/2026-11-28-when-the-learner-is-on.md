# When the learner is on

*So far the second vote count only mattered when a cut turned the learner into a coin. What if the learner is already on?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number: the first applies while L is off, the second once L is on. We showed before that with L off, the second number only matters if the chosen cut severs the link from L to S. With L on, S already uses the second number, so we expected it to matter even for cuts that leave that link alone. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

Our predictions, written down first (commit `ecf90ffe`): the second number matters for cuts that leave the link alone, and, as a riskier guess, two pairs that share the same second number give identical scores on those cuts.

## What we found

Two predictions held and the risky one failed. The sanity check (a stored score reproduced) passed.

- **The second number matters without a cut.** Of the 323 partitions that leave the L-to-S link alone, between 315 and 322 give different scores for (2,1) against (2,3), and the same for (3,1) against (3,2). This held in all four cases we ran.
- **Sharing the second number is not enough.** (2,1) against (3,1) differ in 322, 322, 200 and 0 of those 323 partitions in the four cases. They match completely in only one case.
- **The whole-group score is never above zero at these states.** As worded, that prediction held. But in several cases it is below zero, for example −0.162124 for (2,1) and −0.178687 for (3,1) in one state, which we did not expect to see.

After seeing the numbers (not predicted), and not tested: a plausible reason sharing the second number is not enough is that the "all on" past that switches the learner on uses the first number.

Limits: one L-on state per case (not the best one), four cases, one error rate (0.1).

## The code

- Study: [org_frontier/studies/quota_ls_rule_L1_side/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/quota_ls_rule_L1_side)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/quota_ls_rule_L1_side/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/quota_ls_rule_L1_side/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/quota_ls_rule_L1_side/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
