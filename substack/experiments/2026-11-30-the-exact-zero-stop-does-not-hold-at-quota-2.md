# The exact-zero stop does not hold at quota 2

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/w2111_zero_quota2/`.*

A companion study found that, at quota 3, the four-voter rule (2,1,1,1) stops at a cut whose score is exactly zero in every starting state where two particular light voters are in opposite states, including 11110 and 11101. Raising the quota to 4, at the same misreading rate and the same noise rate, made that exact-zero stop fail. This study asks whether the exact-zero stop still appears when the quota is lowered from 3 to 2, at that same misreading rate and that same noise rate. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

Two of five predictions held. At misreading 0.20, noise 0.465, and quota 2, this rule does not copy the exact-zero stop. In 11110 and 11101, the walk stops at cut 24 with a slightly negative score, −0.000329413726, not at score zero, and not at cut 23. The stop cut is a two-part cut of the other side of the same split, not the joint cut of lights 3 and 4. The same slightly negative stop at cut 24 appears in all six of the other states with those two lights in opposite states.

A later cut is still cheaper in 11110 and 11101: the unique cheapest cuts sit at positions 152 and 301, at normalized score −0.001216692103. The contrast state, 11011, still does not stop at zero: it stops at cut 26 with score −0.000329413726.

- In 11110, the walk stops at cut 24 with score −0.000329413726. The unique cheapest cut is position 152, at −0.001216692103.
- In 11101, the walk stops at cut 24 with the same score. The unique cheapest cut is position 301, at −0.001216692103.
- The other six opposite-light states also stop at cut 24 with a slightly negative score, not at zero.
- In 11011, the walk stops at cut 26 with score −0.000329413726, not at zero.

## What we predicted, and what happened

- **In 11110 and 11101, the walk stops at a cut with score exactly zero: did not hold.** Both stop at a slightly negative score, −0.000329413726.
- **That stop is cut 23, a joint cut of lights 3 and 4: did not hold.** Both stop at cut 24, a cut of the other side of the same split.
- **The other six states with those two lights in opposite states stop the same exact-zero way: did not hold.** All six stop at cut 24 with a slightly negative score.
- **In 11011, the walk does not stop at a cut with score exactly zero: held.**
- **In 11110 and 11101, a later cut is cheaper: held.**

Two of five predictions held.

## What it means

The exact-zero stop is not a general fact about this rule. It held at quota 3, at this same misreading rate and this same noise rate, and it fails both when the quota is raised to 4 and when it is lowered to 2. In both of those other quotas, the walk passes the joint cut of the two opposite lights and stops one cut later, at a slightly negative score. A later, cheaper cut is still sitting further down the list, so the reported score is still not the true cheapest cut. The contrast state, with both of those lights on, still does not stop at zero.

*Reproduce:* `python org_frontier/studies/w2111_zero_quota2/derivation.py`, then `run.py --quick`, then `run.py --write`.
