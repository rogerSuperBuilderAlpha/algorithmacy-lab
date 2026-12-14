# The weakest link comes in two kinds, and a simple rule says which one is weakest

*13 December 2026 · from the lab's study [`weakest_cut_branches`](../../org_frontier/studies/weakest_cut_branches/)*

In our voting setup a coordinator (the hub) reads the voters through noise, and each voter then copies the hub, sometimes wrongly, each with its own chance ε_j. The "weakest link" is the cut that costs the system's integrated information the least. Last time our formula for it missed at 14 points. This time we wrote down a fix and the reason for it before running anything, then tested it on reliability mixes we had not used before, including one voter that copies wrongly 30 to 49 percent of the time beside voters that almost never do. We checked all 8 voting rules with up to 4 voters, and scored every possible cut for 6 of them, 736,614 cuts in all, against the computer.

## What held

- **There are two kinds of weakest cut, and the better of the two is always the weakest.** Kind A cuts the hub's links to the most reliable voters who disagree with the cause. Kind B cuts links *from* a set of voters *to* the hub and nothing else. Taking whichever kind has the smaller score per severed link gave the computer's true lowest score, and the same set of cuts, at all 1,782 points we checked, and at all 24,580 points of a larger arithmetic check. It also gets all 14 points our old formula missed.
- **Kind B has a simple form.** Its score is the product of all voters' chances of copying correctly, times a number that does not depend on any voter's chance at all. At all 100 groups we checked, the computer's score for the kind-B cut divided by that product was the same across different mixes, to 8e-16.
- **The winner switches where the formulas say.** With one unreliable voter at chance e, kind A wins when e is small and kind B wins close to ½. We computed the switch point from the formulas, for example 0.4725 for two voters (one voter at 0.01, hub 0) and 0.2769 for four voters under a weighted rule, and the computer's weakest cut changed kind there at all 32 switch points, with a tie exactly at the switch point. The score moved across the switch by the predicted amount, in one case −0.0086, in another +0.000001.
- **The per-cut formulas were right everywhere.** For every one of the 736,614 cuts the computer's cause and effect scores matched ours to 1.5e-13.

## What did not hold

One of our 8 predictions failed. We predicted kind B could win only if the least unreliable voter among the disagreeing ones had a chance of at least 0.25. The runs found a case at 0.22 (the 2-of-4 rule, the hub at 1, only the third voter disagreeing, chances 0.01, 0.01, 0.22, 0.005). It is only 2 of 1,024 derived cases where kind B wins, but the claim was wrong. The exact condition is the comparison of the two scores; the next study will look for a simple threshold.

## The software's own answer differs

PyPhi's shortcut analysis (`sia`) stops early. It gave the true lowest score at only 93 of 1,796 points and differed from it by between −0.019 and +1.60. We checked every one of the cuts ourselves. We did not study why `sia` stops; another study does.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`, built with a stub for one unused library.*
