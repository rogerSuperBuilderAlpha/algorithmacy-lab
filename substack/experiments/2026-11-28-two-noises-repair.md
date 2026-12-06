# The two-noise formula predicted every new case, and the weakest cut switched where it said

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/two_noises_repair/`.*

The last study ended with a formula I had fitted after my first guess failed. A formula fitted to the cases that suggested it proves little, so this study tests it on cases it never saw. I froze the formula, wrote down its predictions, and only then ran the new cases.

## The formula

A coordinator sits in the middle of a group and reports whether an odd number of people said yes. Errors can flip the coordinator's report (rate p) and each person's copy of it (rate q). The formula says the group's measure (integrated information, Φ, computed exactly with IIT 4.0 in PyPhi) is the smaller of two expressions. One comes from cutting the people's outgoing links, the other from cutting the coordinator's outgoing links. The two cross at a people-error rate of 1 − (2(1 − p))^(1/m) / 2, where m is the number of people.

## What I predicted and what happened

All six predictions held.

- The formula matched PyPhi's Φ in 51 of 51 new cases: groups of three to seven nodes, coordinator error from 0.02 to 0.40, people error from 0.10 to 0.45. The biggest gap was 6e-16, which is rounding.
- I predicted where the weakest cut would switch for six settings. In all 12 cases tested, one hundredth on either side of the predicted rate, the analysis chose the cut the formula named. For four nodes and coordinator error 0.30, the predicted crossing is 0.440656. At 0.430656 the first cut is cheaper (0.062711 against 0.072619) and PyPhi's answer is 0.062711. At 0.450656 the second is cheaper (0.047271 against 0.056332) and PyPhi's answer is 0.047271.
- Each cut's own value matched its own expression, on the side where it wins and on the side where it does not, in 24 of 24 values.
- The state the analysis picks as the likely outcome is the same on both sides of the crossing, so it is the cut that changes, not the state.

## What this does and does not show

The formula is now a tested description of the numbers, not a proof. I still have not derived the two expressions from PyPhi's definitions, and the largest groups tested are small (three cases at six and seven nodes). The scoring code also had a slip: one prediction was first scored as 4 of 12 because of a coding error about which hub state to expect, which I fixed by re-scoring the saved results. No computed number changed.

## Limits

Parity coordinator, all-ones state, up to seven nodes, coordinator error up to 0.40.
