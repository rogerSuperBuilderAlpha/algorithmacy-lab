# One equation decides which kind of weak link wins

*13 December 2026 · from the lab's study [`branch_b_condition`](../../org_frontier/studies/branch_b_condition/)*

In our voting setup a coordinator (the hub) reads the voters through noise, and each voter copies the hub with its own chance of error. Last time we found that the system's weakest link comes in two kinds: cutting the hub's links to the most reliable voters who disagree, or cutting some voters' inputs to the hub. We also found that a simple guess about when the second kind wins was wrong: it won with a voter as reliable as 0.22.

This time we wrote down, before running anything, one equation for when the second kind wins. On one side is a number built from the voters' chances of error (the score of the first kind). On the other is the product of all voters' chances of being right, times a weight from how lopsided the reliable vote is, times a constant that does not depend on any voter's reliability at all.

## What held (all 7 predictions)

- **The equation picked the winner every time.** On fresh reliability mixes, mostly with one voter at 0.18 to 0.23 beside very reliable voters, it gave the right kind of weakest cut and the right score at all 30,300 arithmetic checks and at all 1,676 points where the computer scored every possible cut, 911,144 cuts in all.
- **The constant really is constant.** Across different mixes it agreed to 1e-14.
- **The switch happens where the equation says.** At 26 switch points computed from the equation, the computer's weakest cut changed kind there, with a tie exactly at the switch. For example, with four voters under a 2-of-4 rule, one dissenting voter starts to win the cut at a 0.2087 chance of error.
- **There is no single reliability cutoff.** The second kind won with a disagreeing voter as reliable as 0.2. The cutoff depends on the whole mix, and the equation gives it.

## The software's own answer differs

PyPhi's shortcut analysis (`sia`) stops early. It gave the true lowest score at only 32 of 1,676 points and differed from it by between −0.019 and +1.57. We checked every cut ourselves and did not study why `sia` stops; another study does.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`, built with a stub for one unused library.*
