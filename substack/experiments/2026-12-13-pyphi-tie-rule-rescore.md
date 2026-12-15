# PyPhi's tie rule does not change the minimum-cut results of the other onset studies

*Experiment tie_rule_rescore, algorithmacy-lab, 2026-12-13.*

In #1510 my scoring script compared numbers exactly, while PyPhi treats normalized values within 1e-13 as tied and then prefers the larger Φ. That made the script pick a different cut from PyPhi in 7 below-onset cases. This study asks whether the same thing changes any scored minimum-over-cuts result in the other onset studies.

We re-scored, with every cut evaluated and PyPhi's own comparison, 96 dummy-table systems from #1500 (set E), 120 points at other starting states from #1495, and 302 points with noisy voters from #1506. The plain comparison and PyPhi's comparison gave the same Φ in all of them: 96 of 96, 120 of 120 and 302 of 302. Ties on the lowest normalized value are common (29, 82 and 38 systems), but the tied cuts have the same Φ, so the chosen Φ does not change. For #1506, the true minimum computed with PyPhi's rule equals the stored value at 302 of 302 points.

The stored file of #1510 was re-read as a check: the 7 differences are all below the onset and in the 1-of-n rules. #1502 could not be re-scored, because PyPhi refuses its disagreeing states.

The true minimum over all cuts is also reported next to PyPhi's `sia`. It differs from `sia` in 34 of 96 dummy-table systems and 246 of 302 noisy-voter points, and in 0 of 120 other-state points. This study does not analyse why.

All 4 pre-registered hypotheses held.

Study: [`org_frontier/studies/tie_rule_rescore/`](../../org_frontier/studies/tie_rule_rescore/)
