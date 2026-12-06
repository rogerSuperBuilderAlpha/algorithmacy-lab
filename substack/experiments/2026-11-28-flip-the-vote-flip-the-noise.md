# A vote and its mirror image do not behave alike under abstention, but they match exactly once you flip the noise too

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/mirror_one_sided_noise/`.*

Earlier we found that a vote and its mirror, where "yes" and "no" swap roles, give identical Φ when the noise is even-handed. Abstention is not even-handed: a voter
who abstains shows "no". So does the mirror idea still work? We reasoned that it must turn abstention into its opposite, voters forced to show "yes", and wrote that down,
along with six predictions, before running 11 four-voter rules at three abstention rates. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- **The mirror map is exact.** A vote under abstention has the same Φ as its mirror under forced-yes, at all 36 comparisons, in both directions. This is a relabeling
  argument, so it mostly confirms the code, but it is now checked.
- **Without flipping the noise, the mirror does not match.** This was our weakest guess and it came up short: we said at least 10 of 15 comparisons would differ and 9 did.
  The biggest gap is "all four must agree" against "any one of four". With abstention at 0.1, 0.2 and 0.3, the first drops to 0.728896, 0.455046 and 0.266740, and the second stays at
  1.110842, 1.109178 and 1.010065. In two of the five pairs the values were identical at every rate.
- **There is a mirror of the floor.** Under forced-yes, the state "coordinator yes, every party no" kept exactly the same φ at all 33 points we checked. Under abstention, that state
  changed at every rule. This is the floor we found earlier, seen in the mirror.
- **A stored number reproduced.** "All four" under forced-yes gave ratios 0.999900, 0.998403 and 0.909188, equal to what we had stored for "any one of four" under abstention.

Five predictions were supported and one was refuted.

## What we saw only after the run

Five of the 11 rules showed no change in whole Φ at any rate, under either noise. Two more changed under only one kind of noise. We don't have a formula for which rules do what.

## What it means

Abstention is not a neutral form of noise: it favors "no" voters, and a vote's mirror image only sees the same world if the noise is flipped too. That narrows where to look:
what matters is which constant state sits at the top.

*Reproduce:* `python org_frontier/studies/mirror_one_sided_noise/run.py --write`
