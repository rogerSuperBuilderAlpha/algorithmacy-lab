# The tie issue shows up again, only for OR rules below the onset

*Experiment tie_followup, algorithmacy-lab, 2026-12-13.*

#1513 found that PyPhi's way of breaking ties (normalized values within 1e-13 count as tied, then the larger Φ wins) changed no scored minimum-cut result in the dummy tables of set E, the other states or the noisy-voter states. This study re-runs the dummy sets R and F of #1500 and the five-voter other states of #1495, 157 systems, with every cut evaluated.

**The tie issue does occur, in 5 systems.** They are all dummy-deleted tables of set R, and all are OR rules below the onset: the reduced tables [0, 1, 1, 1] and [0, 1, 1, 1, 1, 1, 1, 1]. In those systems the cuts that tie on the lowest normalized value have different Φ. For an OR rule, isolating a set of voters, each as its own part, costs in proportion to the number of voters isolated, and the severed connections counted grow in the same proportion, so all these cuts tie (#1490). PyPhi returns the cut that isolates all voters, with the larger Φ. A plain-float comparison returns a single-voter cut, with half or a third of that Φ.

Set F (16 of 16), the five-voter other states (75 of 75) and all dummy tables themselves agree between the two rules. PyPhi's `sia` equals the true minimum under PyPhi's rule in all 157 systems.

When the minimum is negative, the tie set has exactly one cut, voters → S, in all 21 such systems. Of 5 pre-registered hypotheses, 3 held; the two that failed are the ones about set R and about which cuts tie.

Study: [`org_frontier/studies/tie_followup/`](../../org_frontier/studies/tie_followup/)
