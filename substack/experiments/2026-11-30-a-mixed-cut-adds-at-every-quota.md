# A mixed cut costs the two cuts added together, at every quota

A mixed cut severs some of the hub's outgoing links to its people and some of the people's outgoing links. In two already-studied cases, the forward-looking cost of that mixed cut was the two separate costs added together. This experiment tests whether that still holds at every quota, on a fresh set of networks. The test uses the measured costs, not a backward-looking divider. The earlier official rows, and the rates used there, were not counted as official cases.

It held. In all 224 official networks, at every quota, in both the all-on and all-off states, the mixed forward-looking cost was the hub-cut cost plus the people-outgoing cost. In the two earlier cases, those pieces also matched the already-confirmed formulas. Outside those cases, the people-outgoing cut can be free, and the mixed cut then costs the same as the hub cut alone. No prediction failed.

A worked even-noise example, with four people and rates 0.18 and 0.12: when the hub needs everyone and everyone is on, the hub-cut cost is 0.401059, the people-outgoing cost is 0.350960, and the mixed cost is 0.752019. When the hub needs only three people and everyone is on, the people-outgoing cut is free, and the mixed cost is 0.401059, equal to the hub-cut cost alone.

A worked uneven-noise example, with four people and rates 0.10/0.23 for the hub and 0.09/0.28 for the people: in the already-studied all-off case where the hub needs one person, the hub-cut cost is 0.171766, the people-outgoing cost is 0.170477, and the mixed cost is 0.342243. When the quota is three and everyone is off, the people-outgoing cut is free, and the mixed cost is 0.171766, equal to the hub-cut cost alone.

The hypotheses were posted at [f1ed9f60](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/f1ed9f609423219b15d6111d243802ce51cc4741) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a backward-looking formula for a mixed or people-outgoing cut at every quota.

Study files: [`org_frontier/studies/mixed_effect_any_quota/`](../../org_frontier/studies/mixed_effect_any_quota/).
