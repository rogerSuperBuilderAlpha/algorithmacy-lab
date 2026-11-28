# One ratio explains the cause value at every cut, including the coordinator's

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/cause_mixed_cuts/`.*

I had been stuck on one fit. For a coordinator that says yes when at least k of m people said yes, the cause side of integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) at the coordinator's cut followed an expression I had fitted but not explained, and my own attempt to derive it had been wrong.

Before running anything new I read how PyPhi builds the number. It does not use the normalised "which past explains the present" table. It uses the plain probability of the present state given the best past, with and without the cut, and weights the log of their ratio. With that, everything fits together. If the coordinator's links are cut, each of the m people becomes a fair coin, so their part of the probability falls from (1 − q) each to one half each. If a group of people is cut, the coordinator's part falls because it now averages over what that group did.

I wrote that down as one rule, computed from the rules of the system alone, committed it, and then checked it on every possible cut, including cuts that mix the coordinator with people, which nobody had predicted yet: 932 cuts across 28 cases.

## What happened

All five predictions held.

- **Cuts without the coordinator:** 452 of 452 matched, to rounding (4.4e-16).
- **Cuts that include the coordinator and at least one person:** 452 of 452 matched.
- **PyPhi's own probability at each cut** equalled the one I computed by hand in all 960 checks.
- **Adding the coordinator to any group of people adds exactly the coordinator-alone value:** 452 of 452 groups. Example, four people needing two, errors 0.06 and 0.12: coordinator alone 0.288111, person 1 alone 0.080432, both together 0.368543, which is the sum.
- **The two headline cases** (coordinator alone, and every node) matched in all 56 checks.

This accounts for the earlier fit: the coordinator's cut is the ratio of "everyone follows the coordinator" to "everyone flips a coin", and that ratio is exactly the fitted expression.

## What I got wrong before

In the earlier study I derived the coordinator's cut from the normalised table and was wrong in all 48 cases. The mistake was the normalising step, not the arithmetic.

## Limits

Three to five people, the all-yes present state, two settings of each error rate, cause side only, and only the threshold coordinator. I did not test parity or conjunctive coordinators, and I have not explained why PyPhi uses the plain probability rather than the normalised table; I only read how it does.
