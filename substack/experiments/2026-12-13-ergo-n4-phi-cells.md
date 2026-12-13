# Even with two simple clues held steady, tightness still tracks how many settling patterns a setup has

*2026-12-13 · study: `org_frontier/studies/ergodic_n4_phi_cells/`*

Last time we found that tightness (how strongly a four-person setup is bound together) mostly stops predicting
loops once we fix how touchy the rules are. But it still tracked the number of settling patterns and, a little,
how long the loops are. Two simple clues about the rules tend to go with loops: how touchy they are, and how many
pairs of people push on each other in opposite directions. So we put the 2,987 setups we had already scored into
groups where both clues are exactly the same, and asked the question inside each group. We wrote down our guesses
first. We also split loops into two kinds, the back-and-forth kind (two states) and longer ones.

## What we found

- **Tightness still tracks the number of settling patterns.** Correlation 0.11 inside the groups, compared with
  0.14 without them. The direction is the same in 19 of 27 groups, and we found no sign that the groups differ.
- **Loop length is a close call.** Tightness's link to how long loops are comes out at 0.05 inside the groups. The
  plausible range runs from just below zero (−0.00) to 0.10, so we cannot say it is there and cannot say it is not.
  We had guessed it would clear zero, and it missed by a hair.
- **Loops are not where the remaining link to the number of patterns lives.** Tightness's link to the number of
  loops inside the groups is 0.04, and its plausible range includes zero.
- **Longer loops, not back-and-forth ones.** Tightness tracks loops of three or more states (0.06) and shows no
  link to two-state loops (−0.01). But the gap between those two numbers is small enough that it could be chance,
  so we are treating it as a hint.

## Why it matters

Whatever tightness knows about the number of settling patterns is not something the two simple rule clues explain,
and it is not mostly loops. The natural next check is the other kind of pattern, resting points, where nobody
changes their answer, inside the same groups.

Numbers, controls and every hypothesis: [`FINDINGS.md`](../../org_frontier/studies/ergodic_n4_phi_cells/FINDINGS.md).
