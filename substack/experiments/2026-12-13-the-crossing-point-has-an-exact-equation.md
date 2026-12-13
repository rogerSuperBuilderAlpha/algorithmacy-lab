# Two curves cross at 22.8% noise, and now we have the equation

*13 December 2026 · from the lab's study [`weight_tie_swap_closed_form`](../../org_frontier/studies/weight_tie_swap_closed_form/)*

Earlier today we found a switch in a small voting setup: one coordinator, one party with two votes, and two
parties with one vote each. The coordinator reads each party's vote, but each reading can be wrong with
some chance, which we call the noise level. As the noise rises past about 22.8%, two things change at once:
the setup's most tightly bound moment moves from one situation to another, and the easiest way to split
the group apart changes from "drop one small party" to "drop both small parties".

This time we asked: can we write down exactly where that happens?

## What we found

Yes, up to one last step. For each of the two situations, the lab's measure of how bound together the group
is (Φ, from integrated information theory) turns out to be a short formula: a simple polynomial in the
noise level times a logarithm. We checked each formula, piece by piece, against the exact PyPhi
calculation at 27 noise levels, for both voting thresholds where the switch happens. They agree to the
last digit the computer keeps (differences of 3 in 10 quadrillion).

Setting the two formulas equal gives one exact equation. It mixes polynomials and logarithms, and we could
not solve it in a neat closed form, so we don't claim one. Solved numerically, the switch is at a noise level
of **0.227993543278700**.

We then checked that number the slow way: we ran the full PyPhi calculation, over every situation the
setup can be in, and narrowed the switch down to a window less than one ten-millionth wide:
0.2279934668 to 0.2279935615. The equation's answer sits inside it, for both voting thresholds.

## What didn't work as written

We also predicted that adding a fourth, one-vote party would remove the switch. It does: from 5% to 40%
noise the "drop one party" situation stays far ahead. But our written rule said it had to stay ahead all
the way to 45%, and at 45% both situations score exactly the same (both below zero, past the point where
this setup falls apart). By our own rule, that prediction counts as failed.

## Why it matters

The switch looked like a sudden change in how the group holds together. It is really two smooth curves
crossing: one situation's score falls faster with noise than the other's. Knowing the exact equation means
the crossing point is no longer a number we read off a simulation; it follows from the rule itself.

*Every number here comes from `results/run_output.txt` in the study folder. Exact IIT 4.0, PyPhi pinned at
`b78d0e342`.*
