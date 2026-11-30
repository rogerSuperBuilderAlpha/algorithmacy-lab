# The two-person formula misses when the quota is one

A two-person outgoing cut already had an exact backward-looking cost when everyone is on and the hub needs everyone. After unofficial checks on already-published mid-quota rates, those checks were used to write down a candidate that covers every quota when everyone is on: the cost is the already-confirmed forward-looking two-person formula, divided by a general factor D that depends on the quota. When the hub needs everyone, that factor agrees with the earlier one, so the new formula agrees with the earlier backward-looking formula. Those same unofficial checks also showed a miss when the quota is one. This experiment tests the candidate, and that predicted miss, on a fresh set of all-on networks. The unofficial checks, and the rates used there, were not counted as official cases. This study does not claim a replacement formula for the quota-one cases.

It held. In all 80 official all-on networks where the quota is at least two, the measured backward-looking cost matched the candidate. In all 32 official all-on networks where the quota is one, the candidate missed. The formula-to-formula check in the already-studied case also held, in all 32 comparisons. No prediction failed.

A worked even-noise example, with four people and rates 0.22 and 0.12: when the hub needs everyone, the cost is 0.213179, matching the candidate. When the hub needs only three people, the same cut costs 0.137622, again matching. When the quota is one, the measured cost is 0.018669, but the candidate says 0.072967.

A worked uneven-noise example, with four people and rates 0.10/0.22 for the hub and 0.07/0.28 for the people: when the quota is one, the measured cost is 0.019651, but the candidate says 0.078495.

The hypotheses were posted at [9bfb3bf1](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/9bfb3bf1d260f91ca1085650b4b6e9df1895162e) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a replacement formula for the quota-one cases.

Study files: [`org_frontier/studies/people_cause_s2/`](../../org_frontier/studies/people_cause_s2/).
