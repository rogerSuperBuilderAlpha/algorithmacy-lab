# The cost of cutting the hub's links to its people does not depend on the quota

A hub can need everyone to be on before it switches on, or it can need only some of them. Earlier we had an exact cost for cutting some of the hub's outgoing links to its people, but only in two cases: everyone on, and the hub needs everyone; or everyone off, and the hub needs just one person.

This experiment asks whether that forward-looking cost changes when the hub's quota is different. It does not. In every all-on network we tested, the cost was the same no matter how many people the hub needed. In every all-off network, the cost was the same formula with the two directions of noise swapped, again no matter the quota. Cutting two of those links always cost exactly twice as much as cutting one.

That held in all 224 networks we designed, with two to five people, every possible quota, even and uneven noise, and both everyone-on and everyone-off starting states. No prediction failed.

The backward-looking cost is a different story. We only claimed the earlier backward-looking formula in the two cases already studied, and it held there. We did not claim a formula for the other quotas, and the official numbers in those other cases did not match that earlier formula.

A worked even-noise example, with four people and noise rates 0.13 and 0.16: the one-link cost is 0.324195 at every quota, on or off. The two-link cost is 0.648389. The whole network scores 0.709687 only in the two already-studied cases, and scores 0 in the other six.

A worked uneven-noise example, with four people and rates 0.05/0.23 for the hub and 0.09/0.31 for the people: every all-on quota has a one-link cost of 0.375931, and every all-off quota has a one-link cost of 0.143665.

The hypotheses were posted at [c6302f5a](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/c6302f5a9dfd015ee52e6439f8830f1a75d6bfab) before the official run. The official runner was written after that commit and was not changed after the run. A few earlier probes, using other rates, are described in the study notes and were not counted as official cases.

Study files: [`org_frontier/studies/hub_cut_any_quota/`](../../org_frontier/studies/hub_cut_any_quota/).
