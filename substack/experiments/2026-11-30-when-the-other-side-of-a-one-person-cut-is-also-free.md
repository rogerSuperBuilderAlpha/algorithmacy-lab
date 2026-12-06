# When the other side of a one-person cut is also free

A one-person outgoing cut already had an exact backward-looking cost in two cases: everyone on, and the hub needs everyone; or everyone off, and the hub needs just one person. After unofficial checks on already-published rates, those numbers were used to write down a candidate for every other quota: looking backward, the same cut is free when everyone is off and the hub does not need just one person, and is not free when everyone is on and the hub does not need everyone. This experiment tests that candidate on a fresh set of networks. The earlier official rows, the unofficial checks, and the rates used there, were not counted as official cases. No replacement formula is claimed for the cases that are not free.

It held. In all 224 official networks, the two earlier cases still matched the earlier formula. In every official all-off network outside those cases, the backward-looking cost was 0. In every official all-on network outside those cases, the backward-looking cost was still positive. No prediction failed.

A worked even-noise example, with four people and rates 0.13 and 0.11: when the hub needs everyone and everyone is on, the backward-looking cost is 0.246469. When the hub needs only three people and everyone is on, the cost is 0.120250, not free. When the quota is three and everyone is off, the cost is 0.

A worked uneven-noise example, with four people and rates 0.07/0.19 for the hub and 0.06/0.25 for the people: in the already-studied all-off case where the hub needs one person, the cost is 0.383392. When the quota is three and everyone is off, the cost is 0. When the quota is three and everyone is on, the cost is 0.100473, not free.

The hypotheses were posted at [0face6e6](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/0face6e6a8ed5eb4e2446f36f63fcf1e6ebad3eb) before the official run. The official runner was written after that commit and was not changed after the run.

Study files: [`org_frontier/studies/people_cause_mid/`](../../org_frontier/studies/people_cause_mid/).
