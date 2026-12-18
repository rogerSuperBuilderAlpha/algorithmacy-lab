# Above the onset, the tie cutoff makes no difference for five voters either

*Experiment tie_tolerance_above, algorithmacy-lab, 2026-12-14.*

#1557 checked whether calling two cut scores tied at 1e-13 (PyPhi), 1e-12 or 1e-9 ever changes anything. It never did, but it did not scan the five-voter systems of #1510 above the onset. This study scans those: 44 tables at four points above the onset, 176 systems, with every cut evaluated.

**It makes no difference here either.** In all 176 systems no cut lies between 1e-13 and 1e-9 above the minimum, so the tie sets at the three cutoffs are identical and the chosen Φ is identical. The minimum is given by exactly one cut in every system, and PyPhi's reported Φ equals the true minimum in 176 of 176. The nearest untied cut is at least 1.9e-04 away. The small gaps seen in #1557, down to 8.7e-08, were all just below the onset.

All 5 pre-registered hypotheses held. A post-hoc look at #1557's stored values suggests the small gaps near the onset shrink with voter count because Φ itself is small there, but this is not tested.

Study: [`org_frontier/studies/tie_tolerance_above/`](../../org_frontier/studies/tie_tolerance_above/)

