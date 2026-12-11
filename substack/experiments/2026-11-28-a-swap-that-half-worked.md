# We guessed a neat swap rule for two kinds of noise. It worked in 11 of 16 cases and broke in the wide ones.

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/noise_swap/`.*

Our votes have two kinds of noise. One is reading noise η: the coordinator misreads what the parties show. The other is
the flip rate ε: each party sometimes flips the copy it takes from the coordinator. For the "any one" and "all must
agree" votes, the whole group's Φ is known to fall by exactly (1 − ε)^n while ε stays at or below η. Above that point
an extra loss kicks in, and we had no formula for it. While looking at stored numbers we noticed that the Φ at
(η = 0.2, ε = 0.1) was exactly the Φ at (η = 0.1, ε = 0.2), which suggested a swap rule: the lower of the two noises costs
(1 − noise)^n, and the higher one sets the starting Φ. We wrote that down, along with the fact that we had peeked,
and then tested it on noise levels we had never run. Φ is computed exactly with IIT 4.0 in PyPhi.

## What we found

- **When reading noise is the larger, the rule held every time.** At 16 of 16 pairs of noise levels, from 3-voter to 5-voter
  votes, the Φ matched the rule to nine decimal places.
- **When the flip rate is the larger, it held at 11 of 16 and failed at the widest gaps.** At reading noise 0.15 and
  flip rate 0.45, the three-voter "any one" and "all must agree" votes had Φ = 0.042148, where the rule said 0.009021: 4.7
  times more. With reading noise 0.05 and flip rate 0.35, the four-voter votes had 0.220134 against 0.007582 (29 times),
  and the five-voter "any one" vote 0.169916 against 0.002516 (68 times).
- **The rule never over-predicted.** At all 32 pairs the real Φ was at least what the rule said. When the rule failed, the
  truth was higher.
- **It did not carry over to other votes.** For a simple majority of three and for weights (1,1,2) needing 2, swapping the
  two noises changed Φ at both pairs we tried, by 1.10 to 1.90 times. The swap is not a general symmetry.

Of five predictions, two were supported (the one for non-extreme votes and the worked example at 0.05 and 0.35),
and three were refuted.

## What we saw only after the run (post-hoc)

The failures are all at the widest gap we tried, 0.30 between the noises, but the three-voter vote with
reading noise 0.05 and flip rate 0.35 was fine, so the gap alone does not decide it. The pattern depends on the number
of voters too. We have no formula for the term that takes over. That is the next thing to find.

## What it means

We did not find the formula for the extra factor. We found that a tempting symmetry holds over a middle range and
fails where the flip rate is far above the reading noise, and that it is only a lower bound there. That narrows where
the missing formula must live.

*Reproduce:* `python org_frontier/studies/noise_swap/run.py --write`, then
`python org_frontier/studies/noise_swap/posthoc.py --write`
