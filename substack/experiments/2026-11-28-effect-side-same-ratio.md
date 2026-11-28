# The effect side follows the same ratio, and the two sides differ by one number

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/effect_group_cuts/`.*

Last time one rule explained the cause side of integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) at every cut of a coordinator that says yes when at least k of m people said yes. The rule: the probability of what happened, with and without the cut, and the log of their ratio, weighted by how much the best past explains the present. The obvious question was whether the effect side, which looks forward instead of back, follows the same rule.

I tried it on one case first: seven cuts, all matched to six digits. Then I wrote down the predictions, committed them, and ran a different set of 28 cases and every possible cut, 804 in all.

## What happened

All five predictions held.

- **Every cut:** 804 of 804 matched the rule, with a largest difference of 1.8e-14.
- **Cuts that leave the coordinator alone:** cutting up to m − k people changes nothing on the effect side, because enough uncut people are still on. All 192 such cuts came out exactly 0, and all 196 of the others were positive.
- **PyPhi's own probabilities and the effect state:** the state was all-yes in every case, and PyPhi's probability at each cut equalled the hand-computed one in all 832 checks.
- **The two sides:** at the coordinator's cut, the effect value divided by the cause value is exactly one number, D, in all 28 cases. Example, four people needing two, errors 0.04 and 0.08: effect 2.420026, cause 0.313929, D = 7.708829.
- **Adding people to a cut of the coordinator** never lowered the value, and left it unchanged exactly when no more than m − k people were added (388 of 388).

One thing worth knowing: D is below 1 in 5 of the 28 cases, all of them ones where every person's yes is needed. There the cause side is the larger of the two at the coordinator's cut. Example, three people all needed, errors 0.18 and 0.30: cause 0.532216, effect 0.409593.

## Limits

Three to five people, the all-yes present state, two settings of each error rate, and only the threshold coordinator. The rule gives the value at a named cut, not the single cut PyPhi reports for the whole system. The rule was first found by looking at one case, which I disclose; the test cases were different.
