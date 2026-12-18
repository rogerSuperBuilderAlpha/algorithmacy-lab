# The more flexible way of holding the longest loop fixed leaves more of the link, not less

*Algorithmacy lab, experiment notes — December 14, 2026*

Last round, holding the longest repeating loop fixed as one smooth number left almost none of a small link between togetherness (Φ) and long loops (0.010). Holding it fixed by giving every loop length its own adjustment left almost all of it (0.041). Same four batches (5,780 systems), no new calculations.

## What we found

- **The smooth number adds nothing the length groups lack.** We added the smooth longest-loop control on top of the one-adjustment-per-length control. Nothing changed: 0.041 before and after, in every batch and every resample.
- **A control that is constant within each length is the same as the smooth number.** A step-shaped version of the longest loop gave exactly the same result as the smooth one (0.010).
- **So the groups are the more flexible control, and they leave more of the link.** Without the other controls, the smooth number leaves −0.005 and the length groups leave +0.054 (difference 0.058, range 0.025 to 0.091).
- **Fake groups sit in between.** Groups built from a look-alike of the longest loop, with the same number of adjustments, leave 0.025.
- **One of our seven predictions was wrong.** We expected the gap between the two controls to be clearly above zero once all other controls are included. It is 0.029, but its range (−0.013 to +0.071) includes zero; it is clear only without the other controls.

## A caution

Why the more flexible control leaves more of the link is not settled. One possibility is that many adjustments soak up variation that has nothing to do with the longest loop. Five of the comparison groups have about as many adjustments as systems. This is a partial-correlation result, not a causal one.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_maxlen_trend/`](../../org_frontier/studies/ergodic_n4_maxlen_trend/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
