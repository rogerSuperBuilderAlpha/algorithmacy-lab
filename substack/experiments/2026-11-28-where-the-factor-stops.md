# Where the error formula stops working depends on the vote, and the 0.648 is a head count

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/factor_crossover/`.*

Earlier posts tested a simple rule for how errors on the way out change the whole group's integrated
information (Φ, computed exactly with IIT 4.0 in PyPhi). If a share ε of the people's copies of the
coordinator's result get flipped, and there are n people, the rule says: take the value with no such errors
and divide by 1 + (ε/(1 − ε))^n. It held exactly for some votes and failed for others, and the last post noticed,
after the run, that two votes ("2 of 4" and "3 of 4") that failed at ε = 0.4 both kept exactly 0.648 of their
no-error value.

This study wrote down in advance that each vote should have its own critical error rate, with the rule
holding below it and failing above it, and that at ε = 0.5 (the copies carry no information) the whole group's
Φ should be zero while the rule says half. It ran eight votes over error rates from 0.1 to 0.5.

## What we found

Three predictions held, three did not.

- **Held:** at ε = 0.5 whole Φ was 0 for all nine vote-and-input-error series, where the rule says 0.5 of the
  no-error value.
- **Held:** for every vote, the rule matched on an initial stretch of error rates and never matched again after
  its first miss (checked up to ε = 0.48).
- **Held:** (1,1,2,2) at 3 matched through ε = 0.38, missed from 0.4, and its ratio at 0.4 was 0.7776, not 0.648.
- **Did not hold:** the guessed second curve for "2 of 4", 5 × (1 − ε)^4, was exactly right at 0.36, 0.38, 0.4 and
  0.44 (0.838861, 0.738817, 0.648000, 0.491725) at a 5% input error rate, as predicted, but wrong at 0.48
  and, at 20% input error, already wrong at 0.44.
- **Did not hold:** "MAJ3 matches at every rate up to 0.48" (it missed at 0.44) and "(1,1,1,2) passing at 3 matches
  up to 0.48" (it missed at 0.48).
- **Did not hold:** "2 of 5 has a ratio above 1 at 0.45" (it was 0.789289).

## The part we saw only after the run

Looking at the missed cases, the second curve is the same each time. The 0.648 is 5 × 0.6^4, where 5 counts the
groups of voters too small to settle a "2 of 4" vote alone (nobody, plus the four single voters); that is the
counting number from [this earlier post](2026-11-23-a-counting-law.md). For (1,1,2,2) at 3 that number is 6, and
the ratio at 0.4 is 6 × 0.6^4 = 0.7776. For (1,1,1,2) at 2 the number is 4, and from ε = 0.3 to 0.4 the ratio is
4 × (1 − ε)^4 (0.960400 at 0.3, 0.518400 at 0.4). For "2 of 5" the number is 6, and at ε = 0.35 the ratio is
6 × 0.65^5 = 0.696174.

So the whole follows the lower of two curves: the original formula, or the counting number times
(1 − ε)^n. Where they cross is that vote's critical rate: 0.2986 for (1,1,1,2) at 2, 0.3033 for "2 of 5", 0.3432
for "2 of 4", 0.3827 for (1,1,2,2) at 3. "3 of 5", majority of three and (1,1,1,2) at 3 never cross, so the
original formula holds for them out to about 0.44. At every error rate from 0.1 to 0.4 except one, this two-curve
rule matched the measured ratio to nine decimal places in 54 of 55 cases, with nothing fitted.

This is a **post-hoc finding**: we saw the numbers first, and the rule was written afterwards. The one miss at 0.4
or below is "2 of 5" at 0.4, where the ratio was 2.3328, above 1. Above 0.4 the rule fits only 4 of 16 cases;
something else takes over there, and the whole's Φ even rises above its no-error value for some votes.

## What it means

The error formula was never wrong everywhere; it is one of two exact curves, and which one applies depends on
how many small groups the vote has. Votes with many small groups ("3 of 5" has 16) stay on the formula;
votes with few ("2 of 4" has 5) leave it at a noise level you can compute. The next study tests this on votes
that were not part of this run.

*Reproduce:* `python org_frontier/studies/factor_crossover/run.py --write`, then
`python org_frontier/studies/factor_crossover/posthoc.py --write`
