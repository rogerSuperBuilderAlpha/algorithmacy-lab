# Why the off lists still match

*Last time we saw that two different vote-count pairs give the same backward-looking list whenever the learner is off, even though the rows of the table that start with the learner on are different. Why don't those different rows change the list?*

## The setup

A mediator S needs a certain number of yes votes from three parties, and a learner L changes that number once it is on. We measure integrated information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware.

We wrote down four predictions first (commit `a5ba15d0`). All four held.

## What we found

The sanity check (the stored score, the known cut, a zero at the original on-state, and the published off-score at 00000) passed.

- **When the learner is off now, the previous-state list puts no weight on any previous state where the learner was on.** That held at all 54 off-states, in all six networks, and it still held after cutting only the links into the learner. The mass on those previous states was 0 in every case.
- **When the learner is on now, those previous states do carry weight.** That held at all 60 on-states. The smallest weight was 0.7867820613690008, at (3, 1) in the "and" setup at 00001. In some on-states the weight was 1.0: the list said the learner must already have been on.
- **Once those previous states carry weight, the two lists differ.** That was the risky prediction, and it held at every on-state. In the "and" setup the lists differed by as little as 0.08253150762257563 (at 10001) and as much as 0.48600000000000065 (at 01111).

The reason is the same latch we already knew about. When the learner is on, it stays on. So if the learner is off now, it cannot have been on a moment ago. The rows of the table that start with the learner on — the only rows where the two vote-count pairs differ — are unused. When the learner is on now, those rows are used, and the lists part ways.

Limits: six networks, one error rate (0.1), three vote-count pairs, two setups. This does not yet explain why some on-states put all of their weight on previous on-states.

## The code

- Study: [org_frontier/studies/why_l0_cause_still_matches/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/why_l0_cause_still_matches)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_l0_cause_still_matches/hypotheses.md)
- Numbers: [results/results.json](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_l0_cause_still_matches/results/results.json)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/why_l0_cause_still_matches/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers
are PyPhi's.
