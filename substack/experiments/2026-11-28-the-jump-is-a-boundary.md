# The jump in the three-voter majority was not about reading noise alone: it is a boundary, and it sits at exactly 0.2

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/maj3_jump_location/`.*

Earlier today we found that a three-voter majority group, with a lot of random flipping (0.44), scores about 0.023 when voters misread the coordinator 15% of the time and about 0.074 when they misread it 20% of the time. That jump was left unexplained. This time we wrote down seven predictions first, then zoomed in and varied the flipping level. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

The jump is a single step, a factor of 3.0, at a misreading level of exactly 0.2: the score is 0.024648547 at 0.199 and 0.073984400 at 0.200. It is not only about misreading. Move the flipping level a little and the same step appears at a different misreading level: at misreading 0.19 it sits at flipping 0.4411, and at 0.21 at flipping 0.4391.

## What we predicted, and what happened

- **Where it is: refuted.** We expected it between 0.16 and 0.19. It is at 0.20.
- **One clean step: held.** Between 0.190 and 0.200 there is one step, and every other neighbouring pair changes by under 5%.
- **A factor between 2.3 and 3.2: held.** It is 3.0016.
- **It moves with the flipping level in a specific way: refuted.** We predicted a jump at flipping 0.48 at a lower misreading level, and none at 0.40 or only a later one. We found none at either, anywhere from 0.10 to 0.30.
- **No jump at the lower flipping levels (0.31, 0.34): held** (and none at 0.37 or 0.40 either).
- **Ties everywhere: held.** At flipping 0.44 at least four states share the top score at every point.
- **Falling after the jump: held.** The score falls at every step from 0.0740 at 0.20 to 0.0647 at 0.30.

Of seven predictions, five held and two were refuted.

## What we saw only after the run (post-hoc, not scored)

The jump is a crossing of a line, not a point. Scanning the flipping level at fixed misreading, we located the line to about seven decimals at three places: flipping 0.4411 at misreading 0.19, 0.4400 at 0.20, and 0.4391 at 0.21. One simple formula, flipping = 0.5 − 0.5 × misreading + misreading², matches all three. But it was fitted with two numbers to three points, so it has only one real check. It is a candidate for the next test, not a result.

If the formula holds, it also explains the misses: at flipping 0.48 or 0.40 the line is never crossed between misreading 0.10 and 0.30. We have not tested that away from misreading 0.2.

## What it means

The unexplained jump is now located exactly, and it is part of a boundary in two noise levels, not a one-off. We do not know why the boundary exists, or whether our formula for it is right.

*Reproduce:* `python org_frontier/studies/maj3_jump_location/run.py --quick`, then `run.py --write` and `python -m org_frontier.studies.maj3_jump_location.posthoc --write`.
