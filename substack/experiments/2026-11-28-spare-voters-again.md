# Three after-the-fact guesses about spare voters held on bigger groups, and the smallest case broke one

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/spare_voter_rule/`.*

Last time a formula for integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) failed for coordinators that say yes when at least k of m people said yes: whole Φ was zero everywhere. I came up with three explanations after seeing that, which does not count as a test. This time I wrote them down as predictions for rules I had not run, including groups of up to seven nodes, committed them, and ran them.

## What happened

Five of six held, and one was refuted.

- **Whole Φ is zero whenever there are spare voters.** In all 24 cases (k below m, up to six people) both sides came out zero, at most 5e-16.
- **The cheapest cut is one person's links.** For six people needing two to five, the cheapest cut was exactly person 1's outgoing links in 16 of 16 cases. For "any yes" I predicted a cut involving at least two nodes. That held for six people (four cases, the cut is five nodes) and failed for two people (0 of 4), where it is one node. So 20 of 24.
- **The past state is the coordinator plus exactly k people on.** True in all 32 cases, for example all but the last person on for six people needing five.
- **Cause-side Φ is positive exactly when k is at least 2.** 32 of 32.
- **The "all yes" formulas still work.** For the controls with three and six people (8 cases), my earlier formulas matched in 8 of 8, to 1e-6. For six people, coordinator error 0.05 and people error 0.02, the effect side is 3.273947 and the cause side 0.901428.
- **A constant ratio.** The old cause formula missed by a fixed factor that does not depend on people error: for six people needing two at coordinator error 0.05 the factor is 5.867623 at both people-error 0.02 and 0.25. This held in 8 of 8 (the factor changes with k and with coordinator error: 1.628998, 0.660279 and 0.345771 for k = 3, 4, 5 at 0.05).

## What I noticed afterwards (not tested)

For "any yes", all eight cuts were the same pattern: everyone's links except person 1's. That also explains why the two-person case counted as one node.

## Limits

Up to six people, the all-yes state only, four combinations of noise per rule. I have no explanation of the constant factor yet, and the choice of person 1 might be which of several equally cheap cuts the code finds first.
