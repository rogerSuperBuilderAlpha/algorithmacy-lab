# A mixed cut with a two-person outgoing piece still adds backward, at every quota

A mixed cut joins one of the hub's links to its people with a two-person outgoing cut. After unofficial checks on already-published rates, those checks were used to write down a candidate: looking backward, that mixed cut costs the two separate backward-looking costs added together, at every quota and in both starting states. This experiment tests that candidate on a fresh set of networks. The unofficial checks, and the rates used there, were not counted as official cases.

It held. In all 224 official networks, the mixed-cut cost was exactly the two separate costs added together. No prediction failed.

A worked even-noise example, with four people and rates 0.16 and 0.10: when the hub needs everyone and everyone is on, the hub-cut cost is 0.219818, the two-person outgoing cost is 0.349408, and the mixed cut costs 0.569226. When the hub needs only three people and everyone is on, the two pieces are 0.119498 and 0.189947, and the mixed cut costs 0.309445.

A worked uneven-noise example, with four people and rates 0.12/0.22 for the hub and 0.07/0.25 for the people: when the quota is three and everyone is off, the two-person outgoing piece is free, and the mixed cut costs the same as the hub cut, 0.074024.

The hypotheses were posted at [c8839a85](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/c8839a85913c999734a878f1d305ca3acbe49d97) before the official run. The official runner was written after that commit and was not changed after the run. This study does not claim a closed-form formula for the two-person outgoing piece of the mixed cut.

Study files: [`org_frontier/studies/mixed_cause_s2/`](../../org_frontier/studies/mixed_cause_s2/).
