# The "any one yes" rule wakes up at a different noise level for each quota, and its best point is 0.84

*We scanned the noise level in steps of 0.01 to find exactly where one kind of group starts to hold together, and where it is strongest.*

## The setup

A mediator S and three parties read a learner L. Each party sees L flipped with chance e, and the parties follow an "or" rule: any one yes is enough. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi): how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware. Earlier we only knew two things: at e = 0.75 the value is zero for both quota pairs, and it is positive by e = 0.80 for (3,1) and by e = 0.85 for (2,1). We wrote six predictions down first (commit `e74365c5`) and ran 32 cases, with e from 0.75 to 0.90 in steps of 0.01.

## What we found

All six predictions held, and the sanity check (eight grid points that match earlier studies to six decimals) passed.

- **Quota (3,1) switches on at e = 0.78.** It is 0 at 0.75, 0.76 and 0.77, then 0.000800 at 0.78.
- **Quota (2,1) switches on at e = 0.82.** It is 0 up to 0.81, then 0.001710.
- **(2,1) peaks at e = 0.84, with 0.023728.** At 0.85 it is 0.017006, at 0.90 it is 0.010443. So 0.85 was not the peak; our earlier grid had stepped over it.
- **Once on, neither one switches off again** up to 0.90.
- **In every on case the best state is the same:** S off, all three parties yes, L off.

After seeing the numbers (not predicted): (3,1) loses 29% between 0.78 and 0.79 (0.000800 to 0.000568) and then declines almost in a straight line, about 0.0000073 per step. The (2,1) peak is 93.2% of the "and" rule's flat value 0.025461.

One thing we saw before writing the predictions: the 0.78 value for (3,1) (0.000800), so that one point was not blind.

## Limits

One error rate of the mediator (r = 0.1), two quotas, one rule. The switch-on points are known to 0.01. We have not explained why these happen where they do.

## The code

- Study: [org_frontier/studies/or_switch_on_grid/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/or_switch_on_grid)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/or_switch_on_grid/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/or_switch_on_grid/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/or_switch_on_grid/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
