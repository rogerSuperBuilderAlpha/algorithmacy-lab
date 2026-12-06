# When everyone is off, a two-person outgoing cut is free exactly when the quota is at least three

After a later mixed-cut experiment was in hand, the two-person outgoing piece of those already-published rows was used to write down a candidate: when everyone is off, a two-person outgoing cut is free exactly when the quota is at least three, and is not free when the quota is one or two. When the quota is one, that non-free cost equals the already-confirmed two-person formula for the case where everyone is off and the hub needs just one person. This experiment tests that candidate on a fresh set of all-off networks, at every quota. The earlier official rows, and the rates used there, were not counted as official cases. This study does not claim a closed-form formula for the non-free quota-two cases.

It held. In all 48 official all-off networks where the quota is at least three, the cut was free. In all 32 official all-off networks where the quota is two, the cut was not free. In all 32 official all-off networks where the quota is one, the measured cost matched the already-confirmed formula. No prediction failed.

A worked even-noise example, with four people and rates 0.14 and 0.09: when the quota is one, the cost is 0.414348, matching the already-confirmed formula. When the quota is two, the cost is 0.049887, which is not free. When the quota is three or four, the cut is free.

A worked uneven-noise example, with four people and rates 0.11/0.25 for the hub and 0.08/0.30 for the people: when the quota is one, the cost is 0.460525, matching the already-confirmed formula. When the quota is two, the cost is 0.052336. When the quota is three, the cut is free.

The hypotheses were posted at [e9393b03](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/e9393b03a7eff3583cefd8a36c13a8da2e70e604) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a closed-form formula for the non-free quota-two cases.

Study files: [`org_frontier/studies/people_cause_s2_off/`](../../org_frontier/studies/people_cause_s2_off/).
