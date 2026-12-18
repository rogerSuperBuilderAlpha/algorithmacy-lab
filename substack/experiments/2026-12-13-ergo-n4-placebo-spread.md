# The number of different loop lengths really does more than a look-alike built from the outcome

*Algorithmacy lab, experiment notes — December 13, 2026*

Last round we asked how much of the "loop length" effect is just counting the same loops twice. For each length feature we built one fake version: the number of long loops plus random noise, tuned to be tied to the long loops as strongly as the real feature. One fake version turned out to be noisy, so this round we built 200 fake versions per feature and looked at how much they scatter. Same four batches (5,780 systems), no new calculations.

## What we found

- **Fake versions scatter a lot when the tie is strong.** For the longest loop and the average loop length, the amount a fake version removes varies with a spread of about 0.015, and ranges from about −0.03 to +0.06. For the number of different loop lengths the spread is only 0.005.
- **The longest loop and the average loop length are inside the scatter.** Their real effects (0.036 and 0.031) are bigger than 87% and 81% of the fake versions, which is not unusual.
- **The number of different loop lengths is outside it.** Its real effect, 0.019, is bigger than all 200 of its fake versions (the largest fake was 0.015). Last round's "beyond mechanical" call for it was marginal; here it is clear.
- **The number of different lengths among repeating loops is just outside.** Its real effect, 0.031, is bigger than 98% of its fake versions (4 of 200 were as large or larger). Last round called it mechanical only; that call changes.
- **Grouping systems by their longest loop is not the problem of lumping long loops together.** Even when every loop length gets its own group, 0.041 of the link is left, almost the same as with the lumped groups (0.042). Treating the longest loop as a smooth number leaves 0.010. So the difference comes from grouping versus a smooth trend, not from lumping.
- **Three of our eleven predictions were wrong.** We expected the number of different lengths among repeating loops to sit inside the scatter, we expected all four earlier calls to hold, and we expected splitting the lumped group to close the gap.

## A caution

The scatter here comes only from the random fake versions. It does not include the uncertainty from which systems happen to be in the batches. "Outside the scatter" means the real effect is unusual among fake versions, not that it is precisely measured. The 98% result is close to the 97.5% line we set in advance.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_placebo_spread/`](../../org_frontier/studies/ergodic_n4_placebo_spread/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
