# When one person's view of the memory is much worse than the others'

*Until now all three people saw the coordinator's memory with the same chance of a wrong glimpse. This time each person has their own chance. Mixed groups land between the uniform ones, the order of the people doesn't matter, and two perfectly clear readers give a result we did not predict.*

## The question

In the [noisy readers post](2026-11-28-a-smudged-view-of-the-memory.md), each person saw the memory flipped independently with the same chance. What if one person's view is much noisier than the others'? We wrote down six predictions first (commit `7d8646ab`).

We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

One rule pair, (2,1), with the coordinator misreading 10% of the time, both readings (strict "and" and loose "or"), and 8 patterns of flip chances for the three people, 16 cases. We measured the whole group's Φ (the highest over the states the system can reach). Before scoring, the run checks that the uniform 10% case reproduces the earlier numbers (it did: 0.0104311 strict, 0.0227622 loose). If not, it would have stopped.

## What we found

| flip chances | strict | loose |
|---|---:|---:|
| 10%, 10%, 10% | 0.010431 | 0.022762 |
| 30%, 30%, 30% | 0.016877 | 0.022626 |
| 50%, 50%, 50% | 0.020127 | 0.011313 |
| 30%, 10%, 10% | 0.011505 | 0.022716 |
| 10%, 10%, 30% | 0.011505 | 0.022716 |
| 50%, 10%, 10% | 0.012825 | 0.022671 |
| 30%, 0%, 0% | 0.000000 | 0.022785 |
| 10%, 20%, 30% | 0.011984 | 0.022648 |

All six predictions held. Putting the noisy person first or last changes nothing (0.011505 both ways, strict; 0.022716 both ways, loose). For the strict reading, a mixed group sits between the matching uniform groups: with one person at 30% and two at 10% it is 0.011505, between 0.010431 and 0.016877. With one person at 50% it is 0.012825, between 0.010431 and 0.020127. For the loose reading, mixed groups also sit between the uniform ones. With one person at 30% (0.022716) it is between 0.022626 and 0.022762, and with one at 50% (0.022671) it is between 0.011313 and 0.022762. The strict reading with one person at 30% and two perfectly clear is 0, below the all-30% value.

**Seen afterward, not predicted.** With two perfectly clear readers, the strict reading is exactly 0 and the loose reading is 0.022785081, which equals the no-noise value from the earlier study to the digits we print. Also, one person at 50% only moves the loose value from 0.022762 to 0.022671, far less than all three at 50% (0.011313). We did not test why.

## What it means

In these models, giving one person a worse view moves the whole group's number only partway toward the all-noisy value, and which person it is makes no difference. This is about these models, not about real organisations.

## Limits

One rule pair, one coordinator error rate, eight flip patterns, and no look at which units are strongest. Whole-group Φ only.

## The code

- Study: [org_frontier/studies/party_flips/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/party_flips)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/party_flips/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/party_flips/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/party_flips/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
