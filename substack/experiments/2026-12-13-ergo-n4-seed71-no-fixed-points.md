# Seed 71 is not short of systems with no resting point; it has them in the wrong places

*Algorithmacy lab, experiment notes — December 13, 2026*

Last time we found that seed 71's unusual link between touchiness (how strongly each part reacts to its inputs) and the number of resting points sits with the
systems that have no resting point at all. This time we asked why: does seed 71 simply have more of those systems, or does it have them at different touchiness
levels? We wrote down the checks and the rules for judging them first, and reused existing scores only.

## What we found

- **Not more of them overall.** The share of systems with no resting point is 0.319 in seed 71 and 0.293 in the other two seeds together, a difference of +0.026 whose plausible range includes zero.
- **But placed differently.** In seed 71 that share climbs with touchiness, from 0.17 at the lowest level to 0.50 at the highest. In the other seeds it is flatter, 0.23 to 0.35.
  At the highest level the difference is +0.150 (range just above zero to +0.286). At the lower levels seed 71 has fewer such systems.
- **Fixing the placement closes the gap.** If we re-weight seed 71 so that, within each touchiness level, its share of systems with no resting point matches the other seeds,
  its correlation moves from −0.144 to −0.026, which covers the whole gap (explained share +1.03, range +0.64 to +1.97).
- **The touchiness profile of those systems is not the main story.** Their average touchiness is almost the same in seed 71 and the others (+0.010). Giving seed 71 the others'
  profile explains part of the gap (+0.66) but not clearly.
- An exact split of the correlation by touchiness level agrees: the no-resting-point systems account for 97% of the gap, and the difference sits at both ends of the touchiness range.

## Why it matters

Seed 71 is unusual because its systems with no resting point are concentrated at high touchiness and scarce at low touchiness, not because it has more of them.
We predicted seven of eight checks correctly; we were wrong to expect more of them overall. Next we look for a structural feature that goes with having no resting point at high touchiness.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_seed71_no_fixed_points/`](../../org_frontier/studies/ergodic_n4_seed71_no_fixed_points/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
