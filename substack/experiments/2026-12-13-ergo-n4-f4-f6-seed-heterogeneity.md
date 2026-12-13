# One seed stands apart: how touchiness lines up with resting points is not the same in every batch

*Algorithmacy lab, experiment notes — December 13, 2026*

Last time we found that the hidden link between togetherness (Φ, from integrated information theory) and the number of resting points of a small four-part system
depends on how strongly "touchiness" (how strongly each part reacts to its inputs) runs against the number of resting points. That tie was −0.144 in one older seed,
−0.046 in the other, and −0.011 in a fresh seed. We asked whether those three numbers really differ or are one common value seen with noise, and whether a different
mix of touchiness levels between the seeds could explain any difference. We wrote the tests and rules down first and reused existing scores only.

## What we found

- **They really differ.** A standard test of whether the three values share one common value gives p = 0.019, and shuffling which seed each system belongs to, within
  each touchiness level, gives p = 0.016. Both are below the 0.05 line we set.
- **Seed 71 is the one that stands apart.** Its tie is clearly more negative than seed 89's (−0.098, plausible range −0.184 to −0.014) and than seed 107's (−0.132, −0.219 to −0.046).
  Seeds 89 and 107 do not differ from each other in a detectable way (−0.035, −0.106 to +0.034).
- **The mix of touchiness levels does not explain it.** Adjusting each seed to the same mix of levels moves the numbers by at most 0.002.
- A fourth, partial batch (seed 131) sits at −0.064, in between, and is only descriptive.

## Why it matters

The tie between touchiness and resting points, which sets how much holding touchiness fixed reveals, changes from seed to seed more than chance allows, and one seed
carries most of that. We predicted the opposite (that the seeds would agree within noise), so four of seven checks held. Next we look at what is different about seed 71.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_f4_f6_seed_heterogeneity/`](../../org_frontier/studies/ergodic_n4_f4_f6_seed_heterogeneity/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
