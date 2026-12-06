# Two kinds of noise: the simple product works only until the weakest cut changes

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/two_noises_parity_hub/`.*

A coordinator sits in the middle of a group, and the people copy what it says. Earlier studies found a formula for each kind of error on its own: errors in the coordinator's own report, and errors in each person's copy of it. Real groups have both. The obvious guess is that the two effects simply multiply. I wrote that guess down before running anything, with exact predictions, and then tested it. Integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) is the measure throughout.

## What I predicted

Φ with both errors would be the coordinator-error factor times the people-error value. The check is clean at the edges: with no people error the guess is the first formula, with no coordinator error it is the second.

## What happened

The guess was right in 35 of 47 cases and wrong in 12. The wrong cases are not scattered. Every one of them is a case where people errors are above the crossing level that the earlier study found for people-only noise, and every one of the 35 right cases is at or below it. The guess underestimated the real value in all 12. At people noise 0.45 it was low by a factor of 1.079914, 1.179250 and 1.474770 for coordinator noise 0.05, 0.10 and 0.20, and those factors were the same for groups of three, four and five nodes.

The crossing itself also moved. I predicted that coordinator errors would leave it where it was, and that held in only 5 of 8 test cases. In the other three, a small coordinator error was enough to keep the other cut in charge.

One prediction held without trouble: two errors always hurt more than either one alone, in all 47 cases. With four nodes, coordinator noise 0.10 and people noise 0.20, the whole group's Φ is 0.187864.

## What I found afterwards (not predicted)

Looking at the misses, I computed the value of the two cuts from the last study separately in five cases. The first cut's value came out as the coordinator-error factor times (1 − q)^m, as I had assumed. The second came out as (1 − p) times the old people-error value, not as the product I had assumed. Replacing the second part and taking the smaller of the two fits all 55 stored cases, and puts the crossing at q = 1 − (2(1 − p))^(1/m) / 2. That is a fit to cases that suggested it. The next study tests it on cases it has not seen.

## Limits

The parity coordinator only, all-ones state, three to six nodes, coordinator noise up to 0.20.
