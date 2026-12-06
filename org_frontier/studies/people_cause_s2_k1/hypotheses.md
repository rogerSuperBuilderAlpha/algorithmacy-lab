# Hypotheses: the two-person formula at quota one uses the flipped mixture weights

A two-person outgoing cut already had an exact backward-looking cost when everyone is on, at every quota except 1. The usual formula mixes two rates with weights 1/4 and 3/4, then divides by the general D. After unofficial checks on already-published `people_cause_mid` rates, and after the official `people_cause_s2` quota-1 rows were in hand, those rows were used to write down a candidate for the missing case: when everyone is on and the quota is 1, the same shape holds after those two weights are swapped (3/4 and 1/4), then divided by the same general D at quota 1. Those unofficial checks, the official `people_cause_s2` rows, and the rates used there, are not official cases here.

This study tests the candidate on a fresh official grid of all-on networks at quota 1. It also checks that the old unflipped formula still misses on that fresh grid, and that, for a one-person cut, the flipped and unflipped weights agree, recovering the already-confirmed quota-1 formula.

## C1

For a one-person outgoing cut, the flipped-weight formula equals the already-confirmed backward-looking one-person formula at quota 1. This is a formula-to-formula check and does not use a new official run.

## H1

In every official all-on network where the quota is 1, the measured backward-looking cost of a two-person outgoing cut equals the flipped-weight candidate.

## H2

In every official all-on network where the quota is 1, the old unflipped formula is not equal to the measured cost.
