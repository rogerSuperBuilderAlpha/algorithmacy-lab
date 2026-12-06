# Two kinds of noise at once: a slipping memory and blurry views of it

*We had measured two kinds of noise one at a time: the memory sometimes records the wrong thing, and the people sometimes see a wrong version of it. This time we turned both on. For the loose reading, the combined effect is almost exactly the two single effects multiplied, until the people's view becomes a coin flip.*

## The question

In [a memory that slips](2026-11-28-a-memory-that-slips.md) the memory's new value was flipped with some chance, and in [a smudged view of the memory](2026-11-28-a-smudged-view-of-the-memory.md) each person saw a flipped view. What happens with both? We wrote down six predictions first (commit `8a43a2ba`).

We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It says how far a setup fails to split into independent parts. It is not a claim that anything is alive or aware.

## What we ran

One rule pair, (2,1), the coordinator misreading 10% of the time, both readings (strict "and" and loose "or"), memory slip chance 0%, 10% or 20%, and view flip chance 0%, 10%, 30% or 50%: 24 cases. We measured the whole group's Φ (the highest over the states the system can reach). Before scoring, the run checks three earlier numbers (0.0200383, 0.0227622, 0.0104311); all reproduced. If not, it would have stopped.

## What we found

Whole-group Φ, strict | loose:

| memory slip \ view flip | 0% | 10% | 30% | 50% |
|---|---|---|---|---|
| 0% | 0 \| 0.022785 | 0.010431 \| 0.022762 | 0.016877 \| 0.022626 | 0.020127 \| 0.011313 |
| 10% | 0 \| 0.020038 | 0.010262 \| 0.020038 | 0.014633 \| 0.019995 | 0.017342 \| 0.009017 |
| 20% | 0 \| 0.016831 | 0.010059 \| 0.016829 | 0.011976 \| 0.016748 | 0.014088 \| 0.006732 |

All six predictions held. The strict reading is 0 whenever the view is perfect, and goes above 0 as soon as the view is flipped sometimes, even with a slipping memory (0.010262 at 10% and 10%); a more blurry view gives a higher value. The loose reading falls as the memory slips more (0.022762, 0.020038, 0.016829 at a 10% view flip). With both noises on, the loose value at 10% and 10% (0.020038) is below both single-noise values (0.020038 for slip alone, 0.022762 for view alone), but only just below the first (by 8e-7). We also predicted that the combined loose value is about the product of the two single effects, relative to no noise at all, and that held within 1% for the four cases we named (0.1%, 0.5%, 0.1% and 0.2% off).

**Seen afterward, not predicted.** That product rule fails when the view is a coin flip (50%): the combined value is 9.4% below the product at a 10% slip and 19.4% below it at a 20% slip. We did not test why.

## What it means

In these models, for the loose reading, the two noises mostly act independently of each other while the people's view stays better than a coin flip, and stop doing so when it doesn't. This is about these models, not about real organisations.

## Limits

One rule pair, one coordinator error rate, three slip chances, four flip chances, whole-group Φ only.

## The code

- Study: [org_frontier/studies/update_and_reading_noise/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/update_and_reading_noise)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/update_and_reading_noise/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/update_and_reading_noise/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/update_and_reading_noise/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
