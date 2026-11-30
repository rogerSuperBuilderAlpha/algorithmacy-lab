# A backward-looking formula that holds at every quota

Earlier we had an exact backward-looking cost for cutting some of the hub's outgoing links to its people, but only in two cases: everyone on, and the hub needs everyone; or everyone off, and the hub needs just one person. Outside those cases the same formula missed. After that work was in hand, those already-published numbers were used to write down a candidate that keeps the same shape and changes only one piece: the mix that goes into the divider D. The new mix is the chance that each person, treated as a fair coin, comes up with at most (group size minus quota) people on. For the all-off state, the four noise rates are flipped and the quota is replaced by one more than the number of leftover people, which is the same swap already used in the earlier studies. This experiment tests that candidate on a fresh set of networks.

It held. In all 224 official networks, including the 160 that sit outside the two earlier cases, the backward-looking cost of a one-link cut, and of a two-link cut, was the forward-looking cost divided by the new D. A two-link cut still cost exactly twice a one-link cut. In the two earlier cases, the new D is the same as the old one, so the earlier formula is recovered. The forward-looking cost still did not depend on the quota. No prediction failed.

A worked even-noise example, with four people and rates 0.12 and 0.16: when the hub needs everyone and everyone is on, the one-link backward-looking cost is 0.245440 and the two-link cost is 0.490881. When the hub needs only three people and everyone is on, the one-link cost is 0.114997 and the two-link cost is 0.229993, matching the new formula.

A worked uneven-noise example, with four people and rates 0.08/0.25 for the hub and 0.08/0.27 for the people: in the already-studied all-off case where the hub needs one person, the one-link cost is 0.326866. When the quota is three and everyone is off, the one-link cost is 0.073687 and the two-link cost is 0.147373, matching the new formula.

The hypotheses were posted at [ae0e1f5c](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/ae0e1f5cc9ab6f6edd7bb9fdc8bab1b442527154) before the official run. The official runner was written after that commit and was not changed after the run. The candidate was read off already-published rows that used other rates, and those rows were not counted as official cases.

Study files: [`org_frontier/studies/general_hub_cause/`](../../org_frontier/studies/general_hub_cause/).
