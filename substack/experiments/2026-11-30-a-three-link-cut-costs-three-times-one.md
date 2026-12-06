# A three-link cut costs three times a one-link cut

We already had a backward-looking formula for cutting one or two of the hub's outgoing links to its people, at every quota. A two-link cut cost exactly twice a one-link cut. This experiment tests the same formula for a three-link cut, and the claim that a three-link cut costs exactly three times a one-link cut, on a fresh set of networks. The earlier official rows, and the rates used there, were not counted as official cases.

It held. In all 192 official networks, at every quota, in both the all-on and all-off states, the backward-looking cost of a one-link cut, and of a three-link cut, was the forward-looking cost divided by D. A three-link cut cost exactly three times a one-link cut. In the two earlier cases, the measured costs also matched the earlier formula. The forward-looking cost still did not depend on the quota. No prediction failed.

A worked even-noise example, with four people and rates 0.17 and 0.11: when the hub needs everyone and everyone is on, the one-link backward-looking cost is 0.204230 and the three-link cost is 0.612690. When the hub needs only three people and everyone is on, the one-link cost is 0.114667 and the three-link cost is 0.344002, matching the new formula.

A worked uneven-noise example, with four people and rates 0.09/0.22 for the hub and 0.07/0.26 for the people: in the already-studied all-off case where the hub needs one person, the one-link cost is 0.318421 and the three-link cost is 0.955262. When the quota is three and everyone is off, the one-link cost is 0.075109 and the three-link cost is 0.225328, matching the new formula.

The hypotheses were posted at [3385378e](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/commit/3385378eeb1cbdc37e73cdf616bb857c851a18f2) before the official run. The official runner was written after that commit and was not changed after the run.

Study files: [`org_frontier/studies/hub_cause_three_links/`](../../org_frontier/studies/hub_cause_three_links/).
