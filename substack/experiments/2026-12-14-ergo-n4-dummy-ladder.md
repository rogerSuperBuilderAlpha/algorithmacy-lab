# One adjustment is enough: the number of adjustments does not explain why length groups leave more of the link

*Algorithmacy lab, experiment notes — December 14, 2026*

Last round we found that holding the longest repeating loop fixed as one smooth number leaves almost none of a small link between togetherness (Φ) and long loops (0.010), while giving every loop length its own adjustment leaves nearly all of it (0.041; with no longest-loop control at all it is 0.046). This round asks why. Same four batches (5,780 systems), no new calculations.

## What we found

- **The number of adjustments is not the reason.** We added the same number of adjustments (1, 5 and 11) as meaningless labels, with the right group sizes but no connection to anything. They left 0.047, 0.041 and 0.050, the same as no control. Many adjustments by themselves neither remove nor add anything.
- **One adjustment is already enough.** A single adjustment, loops of length 3 or more against shorter ones (which is the same as having any long loop at all), leaves 0.036. Adding more groups keeps it between 0.036 and 0.043. None of them drops to the smooth number's 0.010.
- **The rarest, longest loops are not the reason.** Merging the four longest lengths into one group changes nothing (0.0415 against 0.0413). Removing those 47 systems leaves the gap at 0.026, against 0.029.
- **Look-alike groups leave less.** Groups built from a look-alike of the longest loop (same group sizes) leave 0.022 to 0.027, below the real groups.
- **One of our seven predictions was wrong.** We expected a single adjustment to behave like the smooth number. It does not: it leaves 0.025 more.

## A caution

What is left is the shape of the adjustment: a step at the point where cycles begin leaves more of the link than a straight line over the loop lengths. We did not test the shape directly, and none of the differences between a grouped control and the smooth number has a range that excludes zero. The step is also a copy of whether any long loop exists, which is part of what we are measuring. This is a partial-correlation result, not a causal one.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_dummy_ladder/`](../../org_frontier/studies/ergodic_n4_dummy_ladder/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
