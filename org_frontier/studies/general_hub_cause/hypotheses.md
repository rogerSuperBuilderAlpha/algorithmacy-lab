# Hypotheses: a replacement backward-looking formula for a hub-to-people cut at every quota

Pre-registered before the official run.

The backward-looking cost of cutting some of the hub's outgoing links to its people was already confirmed in two cases: everyone on, and the hub needs everyone; or everyone off, and the hub needs just one person. In those two cases the backward-looking cost is the forward-looking cost divided by a number D that depends on the group size and the four noise rates, with D using a mixture weight r = 2^{-m}. In every other official case the same D missed. After those official rows were in hand, they were used to read off a candidate that keeps the same product form and changes only the mixture weight:

    r = 2^{-m} * (the number of ways at most m-k of the m people can be on, if each person is a fair coin)

For the all-off state, the four rates are flipped and k is replaced by m+1-k, which is the same 0/1 swap already used in the earlier studies. When the hub needs everyone, this r is again 2^{-m}, so the earlier formula is recovered. Those already-run rows, and the rates used there, are not official cases for this study. This study tests the candidate on a fresh official grid.

The official grid uses eight fresh 4-tuples, m = 2, 3, 4, and 5, every quota k from 1 through m, and both the all-on and all-off states. That is 224 networks. Each is tested at a one-link cut and a two-link cut.

Bars: 1e-9 for every match comparison.

## Controls

C1. In the two already-studied regimes, the new D equals the earlier D. This is a formula-to-formula check and does not use PyPhi. 1e-9.

C2. In the 64 official networks that sit in those two regimes, the new cause formula equals the earlier confirmed cause formula, and the measured backward-looking cost matches it at e = 1 and at e = 2. 1e-9.

C3. In all 224 official networks, the measured forward-looking cost matches the already-confirmed forward-looking formula, which does not depend on the quota, at e = 1 and at e = 2. 1e-9.

## Hypotheses

H1. In all 224 official networks, including the 160 that sit outside the two already-studied regimes, the measured backward-looking cost of a one-link cut equals the forward-looking cost divided by the new D. 1e-9.

H2. The same holds for a two-link cut in all 224 official networks. 1e-9.

H3. In all 224 official networks, the two-link backward-looking cost is exactly twice the one-link backward-looking cost. 1e-9.

## Deviations to disclose

- The official runner, including process-pool ordering, will be written after this pre-registration and will not be changed after the official run begins.
- The 224 official networks are the only official cases. The candidate was read off the official rows of `hub_cause_beyond_two` (and also matches the already-landed official rows of `hub_cut_any_quota`). Those rows and rates are disclosed above and are not official cases here.
