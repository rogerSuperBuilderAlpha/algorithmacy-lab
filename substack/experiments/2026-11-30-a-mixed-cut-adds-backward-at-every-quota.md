# A mixed cut's backward-looking cost is the two costs added together, at every quota

A mixed cut joins one of the hub's links to its people with a one-person outgoing cut. After unofficial checks on already-published rates, those checks were used to write down a candidate: looking backward, that mixed cut costs the two separate backward-looking costs added together, at every quota and in both starting states. This experiment tests that candidate on a fresh set of networks. The unofficial checks, and the rates used there, were not counted as official cases.

It held. In all 224 official networks, the mixed-cut cost was exactly the two separate costs added together. No prediction failed.

A worked even-noise example, with four people and rates 0.20 and 0.14: when the hub needs everyone and everyone is on, the hub-cut cost is 0.164602, the people-outgoing cost is 0.142652, and the mixed cut costs 0.307254. When the hub needs only three people and everyone is on, the two pieces are 0.100885 and 0.087432, and the mixed cut costs 0.188317.

A worked uneven-noise example, with four people and rates 0.09/0.23 for the hub and 0.08/0.26 for the people: when the quota is three and everyone is off, the people-outgoing piece is free, and the mixed cut costs the same as the hub cut, 0.073529.

The hypotheses were posted at [b37c5fca](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/b37c5fcabc0fed45860ccefc5e35692335dee933) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a closed-form formula for the people-outgoing piece of the mixed cut.

Study files: [`org_frontier/studies/mixed_cause_any_quota/`](../../org_frontier/studies/mixed_cause_any_quota/).
