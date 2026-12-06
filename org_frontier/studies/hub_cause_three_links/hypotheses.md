# Hypotheses: a three-link hub-to-people cut at every quota

Pre-registered before the official run.

The quota-general backward-looking formula says that cutting some of the hub's outgoing links to its people costs the forward-looking cost divided by a number D that depends on the group size, the quota, and the four noise rates. That formula was confirmed on a fresh official grid for a one-link cut and a two-link cut, and a two-link cut cost exactly twice a one-link cut. This study tests the same formula for a three-link cut, and the claim that a three-link cut costs exactly three times a one-link cut, on a fresh official grid. The earlier official rows, and the rates used there, are not official cases here.

The official grid uses eight fresh 4-tuples, m = 3, 4, and 5 (so a three-link cut is possible), every quota k from 1 through m, and both the all-on and all-off states. That is 192 networks. Each is tested at e = 1 and e = 3.

Bars: 1e-9 for every match comparison.

## Controls

C1. In the two already-studied regimes (everyone on and the hub needs everyone, or everyone off and the hub needs one person), the D used here equals the earlier D. This is a formula-to-formula check and does not use PyPhi. 1e-9.

C2. In all 192 official networks, the measured forward-looking cost matches the already-confirmed forward-looking formula, which does not depend on the quota, at e = 1 and at e = 3. 1e-9.

C3. In the official networks that sit in those two regimes, the measured one-link and three-link backward-looking costs match the earlier confirmed cause formula. 1e-9.

## Hypotheses

H1. In all 192 official networks, the measured backward-looking cost of a one-link cut equals the forward-looking cost divided by D. 1e-9.

H2. In all 192 official networks, the measured backward-looking cost of a three-link cut equals the forward-looking cost divided by D. 1e-9.

H3. In all 192 official networks, the three-link backward-looking cost is exactly three times the one-link backward-looking cost. 1e-9.

## Deviations to disclose

- The official runner, including process-pool ordering, will be written after this pre-registration and will not be changed after the official run begins.
- The 192 official networks are the only official cases. The formula was already confirmed at e = 1 and e = 2 on other rates; those rows are disclosed above and are not official cases here.
