# The exact-zero stop does not hold at quota 5

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/w2111_zero_quota5/`.*

At quota 3, the four-voter rule (2,1,1,1) stops at a cut whose score is exactly zero in every starting state where two particular light voters are in opposite states, including 11110 and 11101. That exact-zero stop failed when the quota was lowered to 2, and again when it was raised to 4, at the same misreading rate and the same noise rate. This study asks whether the exact-zero stop still appears when the quota is raised from 3 to 5, at that same misreading rate and that same noise rate. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

Two of five predictions held. At misreading 0.20, noise 0.465, and quota 5, this rule does not copy the exact-zero stop. In 11110 and 11101, the walk stops at the first cut, with a clearly negative score, −0.004614069351, not at score zero, and not at cut 23. That first cut isolates the secretary from the four voters. It is not the joint cut of lights 3 and 4, and it is not the slightly negative later stop we saw at quotas 2 and 4.

The eight states with those two lights in opposite states do not all stop the same way. Two of them, 01101 and 01110, also stop at the first cut, with the same clearly negative score. The other four stop at cut 24 with a slightly negative score, not at zero.

A later cut is still cheaper in 11110 and 11101: the unique cheapest cuts sit at positions 152 and 301, at normalized score −0.006107317222. The contrast state, 11011, still does not stop at zero: it also stops at the first cut, with score −0.004614069351.

- In 11110, the walk stops at cut 1 with score −0.004614069351. The unique cheapest cut is position 152, at −0.006107317222.
- In 11101, the walk stops at cut 1 with the same score. The unique cheapest cut is position 301, at −0.006107317222.
- Of the other six opposite-light states, two stop at cut 1 with the same clearly negative score, and four stop at cut 24 with a slightly negative score. None stop at zero.
- In 11011, the walk stops at cut 1 with score −0.004614069351, not at zero.

## What we predicted, and what happened

- **In 11110 and 11101, the walk stops at a cut with score exactly zero: did not hold.** Both stop at a clearly negative score, −0.004614069351.
- **That stop is cut 23, a joint cut of lights 3 and 4: did not hold.** Both stop at cut 1, a cut that isolates the secretary from the four voters.
- **The other six states with those two lights in opposite states stop the same exact-zero way: did not hold.** Two stop at cut 1, and four stop at cut 24. None stop at zero.
- **In 11011, the walk does not stop at a cut with score exactly zero: held.**
- **In 11110 and 11101, a later cut is cheaper: held.**

Two of five predictions held.

## What it means

The exact-zero stop is not a general fact about this rule. It held at quota 3, at this same misreading rate and this same noise rate, and it fails at quota 2, at quota 4, and now at quota 5. The miss at quota 5 is not the same as the miss at quotas 2 and 4. There, the walk stopped one cut later than the exact-zero cut, at a slightly negative score. Here, in 11110 and 11101, the walk stops at the very first cut, with a clearly negative score, and the eight opposite-light states do not all stop the same way. A later, cheaper cut is still sitting further down the list, so the reported score is still not the true cheapest cut. The contrast state, with both of those lights on, still does not stop at zero.

*Reproduce:* `python org_frontier/studies/w2111_zero_quota5/derivation.py`, then `run.py --quick`, then `run.py --write`.
