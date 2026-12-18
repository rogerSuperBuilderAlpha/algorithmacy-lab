# How long the repeating loops are finally moves the leftover link, but it is close to the thing being explained

*Algorithmacy lab, experiment notes — December 13, 2026*

A small link between togetherness (Φ) and long repeating loops stayed after every feature of the rules we tried (0.046). This round looks at how the systems behave instead of how they are wired: how many different loop lengths a system settles into,
how long its longest loop is, and the average loop length. We used the same four batches (5,780 systems, no new calculations).

## What we found

- **The number of different loop lengths matters.** Holding fixed how many different attractor lengths a system has removed 0.019 of the 0.046 (range 0.005 to 0.034). Counting only the lengths of loops of two or more removed 0.031.
- **The longest loop matters most.** Holding fixed the longest loop removed 0.036 (range 0.0004 to 0.071).
- **Together they leave almost nothing.** After the four length features, 0.010 is left, and the range (−0.029 to +0.050) includes zero. Four columns of random numbers left 0.050.
- **Most of our predictions were wrong.** We expected these features to act like the rule features and remove little. Only 3 of 8 predictions held.

## A caution

These length features are computed from the same repeating loops that the outcome counts. The longest loop and the average loop length each correlate about 0.83 with the number of long loops. So part of the drop is shared definition:
holding the length features fixed holds fixed much of what "long loops" measures. It tells us that the link runs through how long and how varied the loops are, not that there is a separate cause.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_attractor_lengths/`](../../org_frontier/studies/ergodic_n4_attractor_lengths/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
