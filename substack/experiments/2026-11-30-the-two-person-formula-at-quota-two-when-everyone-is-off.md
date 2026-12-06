# The two-person formula at quota two, when everyone is off, uses the flipped weights

After a later experiment showed that a two-person outgoing cut is not free when everyone is off and the quota is two, those already-published quota-two rows were used to write down a candidate: the usual two-person formula still has the right shape, but the two mixture weights are swapped, and then the result is divided by D. The usual weights are one-quarter and three-quarters; here they are three-quarters and one-quarter. This experiment tests that candidate on a fresh set of all-off networks at quota two. The earlier official rows, and the rates used there, were not counted as official cases. This study does not claim a formula for other quotas, or for the case where everyone is on, and it does not claim that the forward-looking formula flips.

It held. In all 32 official all-off networks at quota two, the measured cost matched the flipped-weight formula. The usual unflipped formula missed in all 32 networks, and was always too large. No prediction failed.

A worked even-noise example, with four people and rates 0.13 and 0.10: the cost is 0.051908, matching the flipped-weight formula. The unflipped formula gives 0.220577. With five people, the cost is 0.034892; the unflipped formula gives 0.148268.

A worked uneven-noise example, with four people and rates 0.10/0.26 for the hub and 0.07/0.29 for the people: the cost is 0.054180, matching the flipped-weight formula. The unflipped formula gives 0.232618.

The hypotheses were posted at [fec299f3](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/fec299f3ba6b17bab8d471b0faa6b44a51c2ce8b) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a formula for other quotas, or for the case where everyone is on, and it does not claim that the forward-looking formula flips.

Study files: [`org_frontier/studies/people_cause_s2_off_k2/`](../../org_frontier/studies/people_cause_s2_off_k2/).
