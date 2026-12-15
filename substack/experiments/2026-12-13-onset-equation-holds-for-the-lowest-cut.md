# The onset equation holds for the lowest cut, not just for where PyPhi stops looking

*Experiment onset_all_cuts, algorithmacy-lab, 2026-12-13.*

PyPhi stops checking cuts as soon as it finds one that scores zero or below. In the previous study that made it report 0 for some systems that had a negative cut later in the list. So we asked whether the onset results of #1476 and #1489, the noise level where Φ turns negative and the value just above it, are the lowest cut or only where PyPhi stopped.

We took the 55 voting rules without an ignored voter from those two studies and computed Φ at 198 points around each rule's onset, at the all-zeros state. For each point we evaluated every cut, up to 7,896 cuts for the five-voter rules.

**Above the onset, the reported Φ is the lowest cut.** It equals the formula p1·log2(p1/f) and the winning cut is "every voter to the hub", in all 132 points above the onset. The onset itself is in the same place for the reported and the lowest value: Φ changes sign between 0.000005 below and above the predicted onset for all 55 rules.

**One catch in our own scoring.** The script that found the lowest cut compared numbers exactly, while PyPhi treats values within 1e-13 as equal and then prefers the larger Φ. Below the onset, in the four "1-of-n" rules, several cuts tie on the normalized value, so the script picked a different cut from PyPhi in 7 points. Re-running the comparison with PyPhi's own rule gives agreement in 198 of 198. That re-run was not pre-registered.

**Scores.** As pre-registered and as the script scored them, 2 of 6 hypotheses held. Three failures trace to that comparison, and one to a wrong guess about how many cuts score zero or below just above the onset (we said at most 3; there are 4 to 202).

Study: [`org_frontier/studies/onset_all_cuts/`](../../org_frontier/studies/onset_all_cuts/)
