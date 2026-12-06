# Noise in a coordinator's reading hurts a parity group most, noise on its people hurts least, and our first formula for the people case failed

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/hub_placements/`.*

A coordinator sits in the middle of a group. The people copy what the coordinator says, and the coordinator applies a rule to what the people said. Two rules were studied: "parity" (report whether an odd number of people said yes) and "all yes". Errors can creep in at three places: the coordinator's own report can flip (commit noise), each person's copy of it can flip (people noise), or the coordinator can misread each person (reading noise). Integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) tells how much the group is more than its parts. The question was which place hurts most, and whether we could write the answer as a formula first.

## What held

For the parity coordinator, reading noise turns out to be the same as commit noise at a higher effective rate. If each of m people is misread with probability r, the report is wrong with probability (1 − (1 − 2r)^m)/2. The study checked that the two tables of chances are identical (31 of 31 cases, difference below 1e-15) and that Φ followed the earlier formula at that rate (31 of 31).

For the all-yes coordinator, noise on the people follows the formula from the "one formula, two errors" study (41 of 41 cases), and misreading and people noise gave identical Φ at rates 0.05, 0.10 and 0.20 (12 of 12). One more person raises Φ exactly when noise is below 1/n, and the sign came out right on both sides in 7 of 7 checks. Going from four to five nodes at noise 0.24 it adds 0.010607; at 0.26 it removes 0.009168.

The ordering for parity was as predicted in all 12 cases: people noise hurts least, commit noise comes next, reading noise hurts most. With four nodes at noise 0.10, Φ is 0.249658, 0.190799 and 0.112731 respectively.

## What failed, and the repair

My first formula for parity with people noise held in only 21 of 32 cases. The misses were a two-node group at every rate, and larger groups at high noise (0.30 and 0.45). A related prediction (that adding a person always lowers parity Φ, by a little less than half) failed in 10 of 26 comparisons.

Looking at those misses, I saw that at high noise the effect side equals the all-yes formula instead. The repair takes the smaller of the two expressions. I then wrote down, before computing, what it predicted for 20 new cells: all 20 matched. The two expressions cross at noise 0.292893, 0.370039, 0.405396 and 0.425651 for groups of three to six nodes, and the effect value was on the predicted side of the crossing in 8 of 8 cells just either side of it. The repair is a fit to the 32 cells I had already seen, so only the 20 new cells count as a test.

## A single pair, and a first person who helps

A coordinator with just one person gave (1 − x)(1 + log2(1 − x)) in all 21 cases, in all three of the placements run, the same factor that appears in every earlier formula. This was noticed after the scoring, not predicted.

For parity, the first person added to that pair can raise Φ at high noise (×1.206897 at noise 0.30). Below noise 0.242792 it lowers Φ, as predicted: at 0.23 Φ goes from 0.479656 to 0.459043, and at 0.26 from 0.418542 to 0.445059.

## Limits

Two kinds of coordinator at the all-ones state, up to seven nodes. The parity people-side formula is fitted to PyPhi output, not derived from its definitions. Commit noise for the one-person group was not run.

*Reproduce:* `python org_frontier/studies/hub_placements/run.py --write`
