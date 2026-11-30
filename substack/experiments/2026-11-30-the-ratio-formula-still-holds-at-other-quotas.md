# The formula still holds at other quotas, but the walk can stop earlier

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/other_quotas_early_stop/`.*

The four-voter rule (3,1,1,1) is usually run with a quota of 4. At that quota, when one light voter is off, a six-cut family has backward-looking ratio 4ε(1 − ε), the walk often stops at one of those cuts with a slightly negative score, and a later isolate of the missing voter is cheaper. This study asks whether that picture still holds when the quota is 3 or 5, the two neighbors of the usual quota. Changing the quota changes the transition table, so these are new experiments. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

Four of five predictions held. The six-cut family still has backward-looking ratio 4ε(1 − ε) at both neighboring quotas, in all eight cases. In every case the walk stops at a slightly negative cut, a later isolate of the missing voter is cheaper than the reported cut, and that isolate is the unique cheapest cut in the list of 1,061.

One prediction failed. We said the walk would stop on one of the three two-part cuts in the family. That was true at quota 5, where the walk stops at cut 24 in all four cases. It was not true at quota 3. There the walk stops earlier: at cut 4 when the misreading rate is 0.15, a joint cut of all three lights, and at cut 23 when the misreading rate is 0.30, a joint cut of the two lights. Those earlier cuts are not in the family, but the family is still later in the list, with the same formula.

- At quota 3, misreading 0.15 and noise 0.470, the walk stops at cut 4 with score −0.000283469647. The unique cheapest cut is position 152, at −0.001307726165. The six family cuts still have ratio 0.9964.
- At quota 3, misreading 0.15 and noise 0.490, the walk stops at cut 4 with score −0.000243043376. The unique cheapest cut is position 151, at −0.000905843377.
- At quota 3, misreading 0.30, the walk stops at cut 23 (scores −0.000950861850 and −0.000815257212 at the two noise rates). The unique cheapest cut is 152 at noise 0.470 and 151 at noise 0.490.
- At quota 5, the walk stops at cut 24 in all four cases, and the unique cheapest cut is 152 at noise 0.470 and 151 at noise 0.490.

## What we predicted, and what happened

- **In all eight cases, the six family cuts have ratio 4ε(1 − ε): held.**
- **In all eight cases, the walk stops at a slightly negative cut: held.**
- **In all eight cases, a later isolate of the missing voter is cheaper than the reported cut: held.**
- **In all eight cases, that isolate is the unique cheapest cut: held.**
- **In all eight cases, the walk stops on a two-part cut from the family: failed.** It did at quota 5, and it did not at quota 3.

Four of five predictions held.

## What it means

The formula 4ε(1 − ε) does not depend on the quota: the same six-cut family keeps it when the group is easier to satisfy (quota 3) and when it is harder (quota 5). What does depend on the quota is where the walk stops. At quota 5 it stops on the family, as it did at quota 4. At quota 3 it stops earlier, at a different slightly negative cut, and never reaches the family — the same early-stop pattern already seen on F1 at quota 4. The reported score is still not the true cheapest cut. Next: quotas 2 and 6, and a closer look at the earlier stop cuts at quota 3.

*Reproduce:* `python org_frontier/studies/other_quotas_early_stop/derivation.py`, then `run.py --quick`, then `run.py --write`.
