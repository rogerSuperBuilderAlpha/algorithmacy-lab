# The earlier backward-looking cost formula does not hold outside the two already-studied cases

Earlier we had an exact backward-looking cost for cutting some of the hub's outgoing links to its people, but only in two cases: everyone on, and the hub needs everyone; or everyone off, and the hub needs just one person. After that work landed, a later look at those already-published numbers suggested the same formula would miss in every other case, and that cutting two of those links would still cost exactly twice as much as cutting one, even in those other cases. This experiment tests both claims on a fresh set of networks.

Both held. In the 64 official networks that sit in the two already-studied cases, the backward-looking cost matched the earlier formula. In the other 160 official networks, it missed that formula by more than 0.001 every time. The smallest miss was 0.006484. Cutting two links cost exactly twice as much as cutting one in all 224 networks. No prediction failed. This study does not offer a replacement formula for the other cases.

A worked even-noise example, with four people and rates 0.14 and 0.18: when the hub needs everyone and everyone is on, the one-link backward-looking cost is 0.206877 and the two-link cost is 0.413754. When the hub needs only three people and everyone is on, the one-link cost is 0.104856, not the 0.206877 the earlier formula still gives, and the two-link cost is exactly twice that, 0.209711.

A worked uneven-noise example, with four people and rates 0.07/0.26 for the hub and 0.06/0.30 for the people: in the already-studied all-off case where the hub needs one person, the one-link cost is 0.364340 and the two-link cost is 0.728679. When the quota is three and everyone is off, the one-link cost is 0.076816, not 0.364340, and the two-link cost is 0.153632, exactly twice.

The hypotheses were posted at [15956b74](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/15956b743260a2c703d0e23fd718edecb58ecc7a) before the official run. The official runner was written after that commit and was not changed after the run. The later look at the already-published numbers used other rates and was not counted as an official case.

Study files: [`org_frontier/studies/hub_cause_beyond_two/`](../../org_frontier/studies/hub_cause_beyond_two/).
