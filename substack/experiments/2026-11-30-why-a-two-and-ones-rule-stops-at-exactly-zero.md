# Why a two-and-ones rule stops at exactly zero

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/w2111_stop_at_zero/`.*

An earlier census of the four-voter rule (2,1,1,1) with quota 3 found that in two starting states with one light voter off, 11110 and 11101, PyPhi's walk stops at a cut whose score is exactly zero, not slightly negative, though a later, cheaper cut is still out there. At two earlier points of 11110 the same thing had already happened, at the same cut: a joint cut of lights 3 and 4. This study asks whether that exact-zero stop still appears at a new misreading rate and a new noise rate, and whether it is shared by every starting state in which those two lights are in opposite states. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

All five predictions held. At misreading 0.20 and noise 0.465, both 11110 and 11101 stop at cut 23 with score exactly zero. That cut is a two-part joint cut of lights 3 and 4. The same exact-zero stop at that same cut appears in all six of the other starting states in which those two lights are in opposite states. A later cut is cheaper in both 11110 and 11101: the unique cheapest cuts sit at positions 152 and 301, at normalized score −0.001669969553.

The contrast state, 11011, in which lights 3 and 4 are both on, does not stop at zero. It stops at cut 26 with score −0.000452136487, a different cut.

- In 11110, the walk stops at cut 23 with score 0. The unique cheapest cut is position 152, at −0.001669969553.
- In 11101, the walk stops at cut 23 with score 0. The unique cheapest cut is position 301, at −0.001669969553.
- The same exact-zero stop at cut 23 also appears in 00001, 00010, 01101, 01110, 10001, and 10010.
- In 11011, the walk stops at cut 26 with score −0.000452136487, not at zero.

## What we predicted, and what happened

- **In 11110 and 11101, the walk stops at a cut with score exactly zero: held.**
- **That stop is cut 23, a joint cut of lights 3 and 4: held.**
- **The other six states with those two lights in opposite states stop the same way: held.**
- **In 11011, the walk does not stop at a cut with score exactly zero: held.**
- **In 11110 and 11101, a later cut is cheaper: held.**

Five of five predictions held.

## What it means

At this new misreading rate and this new noise rate, the exact-zero stop is not a one-off of the two missing-voter states. It is the first cut the walk reaches in every state where lights 3 and 4 are in opposite states, and its score is exactly zero, not slightly negative. When those two lights are both on, the walk does not stop there. A later, cheaper cut is still sitting further down the list, so the reported score is still not the true cheapest cut. Next: whether this exact-zero stop still appears when the quota is raised.

*Reproduce:* `python org_frontier/studies/w2111_stop_at_zero/derivation.py`, then `run.py --quick`, then `run.py --write`.
