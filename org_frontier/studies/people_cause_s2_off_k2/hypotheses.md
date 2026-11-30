# Hypotheses: the two-person formula at quota two, when everyone is off, uses the flipped mixture weights

After the official `people_cause_s2_off` quota-2 rows were in hand, those rows were used to write down a candidate: when everyone is off and the quota is 2, the backward-looking cost of a two-person outgoing cut has the same shape as the usual formula, but with the two mixture weights swapped, and with the four rates flipped as in the earlier all-off formulas. The usual weights are 2^{-s} and 1 - 2^{-s}; at this quota-2 all-off case they are 1 - 2^{-s} and 2^{-s}. The result is then divided by the general D from `general_hub_cause` at quota 2, in the all-off state. For s = 2 those weights are 3/4 and 1/4 instead of 1/4 and 3/4. For s = 1 the two versions agree. Those official `people_cause_s2_off` rows, and the rates used there, are not official cases here.

This study tests the candidate on a fresh official grid of all-off networks at quota 2. It does not claim a formula for other quotas, or for the all-on state, and it does not claim that the forward-looking formula flips.

## C1

For a one-person outgoing cut, the flipped-weight formula at quota 2 in the all-off state equals the usual one-person formula divided by the same D. This is a formula-to-formula check: the two mixture weights are equal when s = 1.

## H1

In every official all-off network where the quota is 2, the measured backward-looking cost of a two-person outgoing cut equals the flipped-weight candidate divided by the general D at quota 2.

## H2

In every official all-off network where the quota is 2, the usual unflipped formula, divided by the same D, misses the measured cost.
