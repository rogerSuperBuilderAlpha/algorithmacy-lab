# When everyone is off, a three-person cut is free at a quota of four or more

After unofficial checks on already-published rates, a candidate was written down for a three-person outgoing cut when everyone is off: the cut is free exactly when the quota is at least four, and is not free when the quota is one, two, or three. At those three non-free quotas, the usual formula still has the right shape, after the rates are flipped as in the earlier all-off formulas, and after dividing by D, but the two mixing weights change with the quota. They are one-eighth at quota one, one-half at quota two, and seven-eighths at quota three. This experiment tests that candidate on a fresh set of all-off networks, at every quota. The unofficial checks, and the rates used there, were not counted as official cases. This study does not claim a formula for a two-person cut, or for the case where everyone is on, and it does not claim that the forward-looking formula flips.

It held. In all 24 official all-off networks where the quota is at least four, the cut was free. In all 24 official networks at quota one, the measured cost matched the one-eighth formula. In all 24 official networks at quota two, it matched the one-half formula. In all 24 official networks at quota three, it matched the seven-eighths formula. No prediction failed.

A worked even-noise example, with four people and rates 0.15 and 0.11: when the quota is one, the cost is 0.504271. When the quota is two, the cost is 0.110263. When the quota is three, the cost is 0.013187. When the quota is four, the cut is free.

A worked uneven-noise example, with four people and rates 0.09/0.27 for the hub and 0.06/0.28 for the people: when the quota is one, the cost is 0.737813. When the quota is two, the cost is 0.130933. When the quota is three, the cost is 0.014415. When the quota is four, the cut is free.

The hypotheses were posted at [ace5e148](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/ace5e148d20641d8425edab90b9880922d8b3919) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a formula for a two-person cut, or for the case where everyone is on, and it does not claim that the forward-looking formula flips.

Study files: [`org_frontier/studies/people_cause_s3_off/`](../../org_frontier/studies/people_cause_s3_off/).
