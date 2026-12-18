# PyPhi's answer for a system with an ignored voter is not always the lowest value it could have found

*Experiment FS-53, algorithmacy-lab, 2026-12-13.*

Last time, with an ignored voter in the rule, the lowest score over all the ways to cut the system came out as the smaller of 0 and the score of the same rule with that voter deleted. We tried to explain why, wrote down exact predictions first, and tested them on 89 runs.

**The explanation holds for the lowest score.** We checked every cut on 48 systems with one ignored voter and the same system with that voter deleted. The lowest value of the first was exactly the smaller of 0 and the lowest value of the second, to 3e-16, in all 48. The cut that reaches it is the one that reaches the lowest value of the smaller system, with the ignored voter added to one side. When the smaller system's best cut is "every voter to the hub", the best cut here is "every voter, the ignored one included, to the hub" (18 of 18 predicted cases).

**It does not hold for the number PyPhi reports.** PyPhi stops looking as soon as it finds a cut that scores zero or below. The lowest score can be negative here, so the cut it stops on is not always the lowest. With the ignored voter, a zero-score cut comes early in the list, and PyPhi reported 0 where a negative cut existed later. This happened in 4 of the 48 comparisons, so "the smaller of 0 and the deleted-voter score" held for PyPhi in 44 of 48. Across all 96 systems, PyPhi's reported value is not the lowest over all cuts in 34 (18 of the 48 with an ignored voter, 16 of the 48 without).

**Where our predictions failed.** Our exact values came from the onset equation of the earlier study. They were right for all 41 runs on rules from earlier studies and on the 5-voter rules, but wrong in 20 of 48 runs on new random rules. In those 20 the value was negative where we predicted 0. Of five written hypotheses, one held (the attaining cut). The equation describes the rules it was built on, not every rule.

What this means: a negative Φ from PyPhi is a real value for the cut it stopped on, and it may not be the lowest cut. We did not check this on the tables of the earlier onset studies.

Study: [`org_frontier/studies/dummy_min_cut/`](../../org_frontier/studies/dummy_min_cut/)
