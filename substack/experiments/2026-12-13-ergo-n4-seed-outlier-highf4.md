# At high touchiness, seed 71 really does have more systems with no resting point

*Algorithmacy lab, experiment notes — December 13, 2026*

Earlier we found that seed 71 has more systems with no resting point than the other seeds when touchiness is high (6.25 or above): 0.397 against 0.313, a gap of +0.084.
But that comparison picked seed 71 after seeing the data. So we ran the same calibration as in the last two studies, which asks whether any seed is an outlier
once that choice is accounted for. We wrote the predictions down first and reused existing scores only.

## What we found

- **Seed 71 is an outlier at high touchiness.** A gap as large as seed 71's came up in only 19 of 10,000 random splits, p = 0.0020. Keeping the touchiness mix fixed gives p = 0.0035,
  and regrouping the systems from scratch inside every split gives p = 0.0020.
- **The low-touchiness side was different.** There, no seed was an outlier (p about 0.10, last study). So seed 71's oddity sits on the high-touchiness side.
- **It is about how many systems have no resting point, not about the correlation within high touchiness.** Looking only at high-touchiness systems, the link between touchiness and resting points does not single out any seed (p = 0.5649).

## Why it matters

Seed 71's high-touchiness pattern holds up under every calibration we ran. What produces it is still open: pair types and edge counts did not explain it.
Seven of eight checks came out as predicted.

*Method details, code and every number:* [`org_frontier/studies/ergodic_n4_seed_outlier_highf4/`](../../org_frontier/studies/ergodic_n4_seed_outlier_highf4/).
The calculation uses exact IIT 4.0 PyPhi (pinned version); one unused helper library is replaced by a stub, disclosed in the study.
