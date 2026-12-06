# Hypotheses: when everyone is off, a three-person outgoing cut is free at quota four or more, and uses weights 1/8, 1/2, and 7/8 at quotas one, two, and three

After unofficial checks on already-published `people_cause_s2_off` rates, those checks were used to write down a candidate: when everyone is off, a three-person outgoing cut is free exactly when the quota is at least 4, and is not free when the quota is 1, 2, or 3. At those three non-free quotas, the backward-looking cost has the same shape as the usual formula, with the four rates flipped as in the earlier all-off formulas, then divided by the general D from `general_hub_cause`, but with mixture weight 1/8 at quota 1 (the usual 2^{-s} weight), 1/2 at quota 2, and 7/8 at quota 3 (the flipped 1-2^{-s} weight). Those unofficial checks, and the rates used there, are not official cases here.

This study tests the candidate on a fresh official grid of all-off networks, at every quota, for a three-person outgoing cut. It does not claim a formula for a two-person cut, or for the all-on state, and it does not claim that the forward-looking formula flips.

## C1

In every official all-off network where the quota is 1, the measured backward-looking cost of a three-person outgoing cut equals the usual formula with mixture weight 1/8, divided by the general D at quota 1.

## H1

In every official all-off network where the quota is at least 4, the three-person outgoing cut is free.

## H2

In every official all-off network where the quota is 3, the measured backward-looking cost equals the formula with mixture weight 7/8, divided by the general D at quota 3.

## H3

In every official all-off network where the quota is 2, the measured backward-looking cost equals the formula with mixture weight 1/2, divided by the general D at quota 2.
