# With five voters, the same two kinds of weak link and the same equation

*13 December 2026 · from the lab's study [`five_voter_branches`](../../org_frontier/studies/five_voter_branches/)*

In our voting setup a coordinator (the hub) reads the voters through noise, and each voter copies the hub with its own chance of error. We had found that the system's weakest link comes in two kinds, and one equation says which kind wins. All of that was tested with at most four voters. This time we added a fifth, wrote down beforehand that nothing should change, and checked.

## What held (all 6 predictions)

- **Same rule, same equation.** Across 4 voting rules and 14 new reliability mixes, the rule picked the right weakest cut and score at all 10,080 arithmetic checks, and at all 72 points where the computer scored every possible cut (7,896 cuts per point, 568,512 in all).
- **The switch points were where the equation said.** At 8 switch points computed in advance, the computer's weakest cut changed kind exactly there.
- **The cut that severs inputs to the hub matters more with five voters.** It was the weakest cut at 41 of the 72 points. Under a 2-of-5 rule, with the hub at 1, the other four voters very reliable and one voter going against them, it wins once that voter's chance of error passes 0.0485.

## The software's own answer differs

PyPhi's shortcut analysis (`sia`) gave the true lowest score at only 18 of 72 points and differed from it by between −0.036 and +0.26. We checked every cut ourselves and did not study why `sia` stops; another study does.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`, built with a stub for one unused library.*
