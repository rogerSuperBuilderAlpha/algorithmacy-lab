# A backward-looking formula for the people-outgoing cut when everyone is on

A one-person outgoing cut already had an exact backward-looking cost in two cases: everyone on, and the hub needs everyone; or everyone off, and the hub needs just one person. After a later mid-quota experiment was in hand, those already-published all-on numbers were used to write down a candidate that covers every quota when everyone is on: the cost is the already-confirmed forward-looking people-outgoing formula, divided by a general factor D that depends on the quota. When the hub needs everyone, that factor agrees with the earlier one, so the new formula agrees with the earlier backward-looking formula. This experiment tests that candidate on a fresh set of all-on networks. The earlier official rows, and the rates used there, were not counted as official cases.

It held. In all 112 official all-on networks, at every quota, the measured backward-looking cost matched the candidate. No prediction failed.

A worked even-noise example, with four people and rates 0.21 and 0.10: when the hub needs everyone, the cost is 0.132300. When the hub needs only three people, the same cut costs 0.083269.

A worked uneven-noise example, with four people and rates 0.08/0.24 for the hub and 0.06/0.27 for the people: when the quota is one and everyone is on, the cost is 0.043319.

The hypotheses were posted at [ae013a2e](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/ae013a2e2834024f6c21a57d18cbc8be7fe177b6) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a formula for a two-person outgoing cut, or for the all-off state outside the already-studied case.

Study files: [`org_frontier/studies/people_cause_any_quota/`](../../org_frontier/studies/people_cause_any_quota/).
