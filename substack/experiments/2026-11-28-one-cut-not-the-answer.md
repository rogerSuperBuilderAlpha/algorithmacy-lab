# The spare-voter formula is about one cut, which is why it looked broken for "everyone must say yes"

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/cut_level_cause_law/`.*

Two posts ago I had a formula for the cause side of integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) for a coordinator that says yes when at least k of m people said yes. It matched PyPhi whenever there were spare voters, but it disagreed when everyone was needed, and I did not know why. The last post showed that PyPhi often has several equally cheap cuts and reports the first one. So I guessed that the formula was never about "the" answer; it was about one particular cut, the one on person 1's links. I wrote my predictions down, committed them, and checked 40 new cases by evaluating that cut directly.

## What happened

Nearly everything held, and one guess was wrong.

- **The formula describes person 1's cut, everywhere.** In all 40 cases the cause value at that cut matched the formula, to at most 1.7e-16: spare voters (20 of 20), everyone needed (12 of 12), and "any one yes" (8 of 8). For three people needing all three, errors 0.06 and 0.12: 0.627885.
- **When everyone is needed, PyPhi reports a different cut.** The reported cause was higher than person 1's cut value in all 12 cases, between 1.60 and 3.76 times as high (1.686842 against 0.627885 in the example above). That is the old disagreement: the formula was right for its cut, and PyPhi's winner was another cut.
- **Cutting all the people's links.** It has a lower cause value than the formula when more than half of the possible groups of voters say yes, and a higher one when fewer do (16 of 16). It is never one of the zero-Φ cuts, because its effect side is positive (20 of 20), so it is never the cut PyPhi reports for spare voters.
- **Refuted: the effect side at person 1's cut for "any one yes".** I predicted a positive value; it is exactly 0 in all 8 cases (0 of 8). So person 1's cut ties with the reported one there; the reported cause of 0 comes from a different, tied cut.

## Limits

Up to five people, the all-yes present state, four combinations of noise. I still have not derived the formula from first principles; this only shows which quantity it measures.
