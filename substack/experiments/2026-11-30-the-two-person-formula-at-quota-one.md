# The two-person formula at quota one uses the flipped weights

A two-person outgoing cut already had an exact backward-looking cost when everyone is on, at every quota except one. The usual formula mixes two rates with weights 1/4 and 3/4, then divides by a general factor D. After unofficial checks on already-published mid-quota rates, and after a later official experiment showed that the usual formula misses when the quota is one, those already-published rows were used to write down a candidate for the missing case: when everyone is on and the quota is one, the same formula holds after those two weights are swapped, then divided by the same factor D at quota one. This experiment tests that candidate on a fresh set of all-on networks at quota one. The earlier official rows, the unofficial checks, and the rates used there, were not counted as official cases.

It held. In all 32 official all-on networks at quota one, the measured backward-looking cost matched the flipped-weight candidate. The old unflipped formula missed in all 32 of those networks. For a one-person cut, the flipped and unflipped weights are the same, so the already-confirmed quota-one formula is recovered. No prediction failed.

A worked even-noise example, with four people and rates 0.18 and 0.11: when the quota is one, the cost is 0.020571, matching the candidate. The old formula says 0.083432. With five people and the same rates, the cost is 0.010031, again matching, while the old formula says 0.040681.

A worked uneven-noise example, with four people and rates 0.09/0.23 for the hub and 0.06/0.26 for the people: the cost is 0.019446, matching the candidate. The old formula says 0.077295.

The hypotheses were posted at [0fae660f](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/0fae660f51a9eaeb96e1604a63b8e640a5004082) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a formula for other quotas, or for the all-off state.

Study files: [`org_frontier/studies/people_cause_s2_k1/`](../../org_frontier/studies/people_cause_s2_k1/).
