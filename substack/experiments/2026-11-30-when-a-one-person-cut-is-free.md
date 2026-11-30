# When a one-person outgoing cut is free

A one-person outgoing cut already had an exact forward-looking cost in two cases: everyone on, and the hub needs everyone; or everyone off, and the hub needs just one person. After a later mixed-cut experiment was in hand, those already-published numbers were used to write down a candidate for every other quota: in those other cases the same cut is free. This experiment tests that candidate on a fresh set of networks. The earlier official rows, and the rates used there, were not counted as official cases.

It held. In all 224 official networks, the one-person outgoing cut had its usual cost in the two earlier cases, and was free in every other case. No prediction failed.

A worked even-noise example, with four people and rates 0.19 and 0.13: when the hub needs everyone and everyone is on, the cost is 0.322974. When the hub needs only three people and everyone is on, the same cut is free.

A worked uneven-noise example, with four people and rates 0.11/0.21 for the hub and 0.05/0.29 for the people: in the already-studied all-off case where the hub needs one person, the cost is 0.162996. When the quota is three and everyone is off, the cut is free.

The hypotheses were posted at [85a8f640](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/85a8f640af7c1df0b577d182e2930efafa93c125) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a backward-looking formula for a people-outgoing cut at every quota.

Study files: [`org_frontier/studies/people_effect_free/`](../../org_frontier/studies/people_effect_free/).
