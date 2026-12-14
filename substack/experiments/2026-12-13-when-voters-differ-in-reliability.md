# When voters are reliable to different degrees, the weakest link usually runs to the most reliable dissenter, but not always

*13 December 2026 · from the lab's study [`voter_reliability`](../../org_frontier/studies/voter_reliability/)*

In our voting setup a coordinator (the hub) reads the voters through noise, and each voter then copies the hub, sometimes wrongly. Last time every voter had the same chance of copying wrongly. This time each voter has its own chance, ε_j. We wrote down what should happen before running anything, then ran all 8 voting rules with up to 4 voters, using 14 to 33 different mixes of reliabilities per number of voters, including mixes chosen to sit right where a prediction would switch.

## What held

- **The "what happens next" side depends on the voters' chances only through two combined numbers.** One is the product of the chances of copying correctly, the other the product of the odds of copying wrongly. So two very different mixes with the same products have the same point where the coordinator's next move flips from 0 to 1. This held at all 378 pattern-and-mix pairs we checked.
- **The cause the system settles on is a reliability-weighted majority.** A reliable voter who disagrees can outweigh several unreliable ones. At 1,104 test points the weighted majority and the plain majority disagree, and the computer followed the weighted one every time. We also put voter 1's chance just below and just above the point where it stops outweighing the others (about 0.1552 for 3 voters), and the cause flipped exactly there at all 352 points.
- **Where our formula for the weakest cut holds, it picks the most reliable voters who disagree**, not the least reliable ones. We had guessed the opposite in our backlog, and the derivation said otherwise; the runs agree with the derivation. At 158 points the weakest cut took only some of the disagreeing voters, and each time it took the most reliable ones.
- **The predicted switch happened.** With 3 voters, when voter 1's chance passes 0.256, the weakest cut changes from cutting the hub's link to voter 1 alone to cutting its links to voters 1 and 2. With 4 voters the switch is at 0.2048, from voter 1 alone to voters 1, 2 and 3. It happened at all 80 switch points, and at the switch value itself the two cuts tied, as predicted. The score fell across the switch by the predicted amount, for example from −0.390 to −0.520 (predicted fall 0.130) for one rule.

## What did not hold

Two of our 13 predictions failed. Our formula for the weakest cut, and our description of which voters it targets, matched the computer at 942 of 956 points but not at 14. At those 14 the weakest cut is of a different kind: it cuts links *from* voters *to* the hub, and cuts none of the hub's links to the voters. The score is negative there because of the "what happens next" side, not the cause side. All 14 have a disagreeing voter whose chance of copying wrongly is at least 0.3, sitting beside much more reliable voters. For example, with 2 voters and chances 0.01 and 0.45, the true lowest score is −0.0473, while our formula gave −0.0469.

After seeing this we checked, without claiming it as a prediction, a wider rule: take the better of the best cut of the predicted kind and the best cut of this other kind. It matched the true lowest score at all 956 points, and at all 22,080 combinations of a larger arithmetic check. It is the next thing to test properly.

## The software's own answer differs

PyPhi's shortcut analysis (`sia`) stops early. It gave the true lowest score at only 10 of 956 points, and was higher than it by up to 1.63. We checked every one of the 365,804 cuts ourselves. We did not study why `sia` stops; another study does.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at `b78d0e342`, built with a stub for one unused library.*
