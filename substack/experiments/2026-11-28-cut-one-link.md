# Cutting one link at a time: the same ratio, and a surprise about who the coordinator hears

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/cause_effect_link_cuts/`.*

So far I had only cut whole nodes: everything one party says, to everyone. For a coordinator that says yes when at least k of m people said yes, the last two studies showed that the cause side and the effect side of integrated information (Φ, computed exactly with IIT 4.0 in PyPhi) at those cuts both come from one ratio: how likely the present state is with and without the cut.

This time I cut individual links, the line from the coordinator to one person or from one person to the coordinator, in every combination. I extended the ratio link by link on paper, committed the predictions, and then ran 2,796 combinations across 20 cases, on both sides.

## What happened

All five predictions held.

- **Cause side, all 2,796 combinations:** matched, to rounding (1.3e-15).
- **Effect side, all 2,796 combinations:** matched (4.0e-15).
- **PyPhi's own probabilities** equalled the ones I computed by hand in all 5,592 checks.
- **The surprise, which held in all 92 checks:** cutting the link from the coordinator to one person costs the same whether that person said yes or no in the past that best explains the present, because the person copies the coordinator either way. Cutting the link from a person to the coordinator costs nothing on the cause side if that person said no. Example, four people needing two, errors 0.07 and 0.10: coordinator to person 1, 0.074529; coordinator to person 3 (a "no" in the past), also 0.074529; person 1 to coordinator, 0.078687; person 3 to coordinator, exactly 0.
- **The two kinds of link add up:** cutting both families at once gives exactly the sum of cutting each (2,388 of 2,388).

## Limits

Three or four people, the all-yes present state, two settings of each error rate, and only the threshold coordinator, where people are linked to the coordinator and not to each other. This gives the value at a named set of links, not the single cut PyPhi reports for the whole system.
