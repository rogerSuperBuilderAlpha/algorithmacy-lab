# Changing the quota rule: one new setting is an exact copy of an old one, and the strongest case is 0.067877

*We tried seven new quota rules for the mediator in our noisy-reader setup. One turned out to give exactly the same numbers as an old one.*

## The setup

A mediator S needs a certain number of yes votes from three parties. A learner L remembers when things went well and changes that number: the first number applies while L is off, the second once L is on. So far we had only used (3,1) and (2,1). This time we tried seven more: (3,2), (1,2), (1,3), (2,3), and the three where L changes nothing, (1,1), (2,2), (3,3). The parties read L through noise e (0.0, 0.1, 0.5 or 0.9) under an "and" rule or an "or" rule. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware. We wrote six predictions first (commit `ab34891c`) and ran 56 new cases. A check on 16 old cases matched earlier results to six decimals.

## What we found

Five of six predictions held; one failed.

- **Quota (3,2) gives exactly the same numbers as (3,1)**, in all 8 cases we ran (for example "or" at e = 0.0 is 0.005782 for both). That was not predicted; we noticed it after the run.
- **The largest value is 0.067877**, for the "or" rule at no noise with quota (1,2), (1,3) or (1,1).
- **Held:** the "and" rule gives 0 at no noise for all seven; the "or" rule at no noise is positive even when L changes nothing ((1,1) 0.067877, (2,2) 0.022626, (3,3) 0.000826); nothing exceeds 0.2.
- **Failed:** we guessed the "or" rule would be positive at e = 0.9 for at least five of the seven. It is positive for four: (3,2), (1,2), (1,3) and (2,3). All three equal-quota ones are 0.

After seeing the numbers (not predicted): with equal quotas the "or" rule falls to 0 at e = 0.5 and e = 0.9. (1,2) and (1,3) agree at no noise and at e = 0.1 (0.067877 and 0.049482) but not at 0.5 or 0.9.

We saw the old (3,1) and (2,1) values before writing the predictions.

## Limits

One mediator error rate (r = 0.1) and four noise levels. We have not explained why (3,2) matches (3,1).

## The code

- Study: [org_frontier/studies/other_quota_pairs/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/other_quota_pairs)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/other_quota_pairs/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/other_quota_pairs/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/other_quota_pairs/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
