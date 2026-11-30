# A different missing voter still stops early

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/sister_11110_states/`.*

An earlier study found that when everyone but the last light voter is on, PyPhi's walk stops at the 24th cut, a two-part cut with a slightly negative score, and never reaches a later, cheaper cut that isolates the missing voter. This study asks whether that first stopping cut changes when a different light voter is the one who is off. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

The three light voters are interchangeable in the rule, but the walk list is not: it is ordered by node index. When the last-but-one light voter is off, the 24th cut is the same kind of cut as before, aimed symmetrically at those two lights. When the first light voter is off, that voter sits in the source of the 24th cut, so a later cut that isolates the missing voter was the predicted stopping place.

## What we found

When the last-but-one light voter is off, the walk again stops at the 24th cut, with the same slightly negative scores as before. A later cut that isolates the missing voter is cheaper and is never reached.

When the first light voter is off, the walk does not stop at that isolate-off cut. It stops two places later than the usual 24th cut, at a different two-part cut, still with a slightly negative score. The isolate-off cut is again cheaper, but the walk never reaches it.

- At misreading 0.10 and noise 0.474, the last-but-one-off state stops at cut 24, score −0.000276890. The later isolate-off score is −0.001365214, cheaper than the reported −0.000046148.
- At misreading 0.30 and noise 0.476, it stops at cut 24, score −0.000177404. The later isolate-off score is −0.000945800, cheaper than the reported −0.000029567.
- At those same two points, the first-light-off state stops at cut 26, with the same two scores, not at the predicted isolate-off cut (cut 45).

## What we predicted, and what happened

- **Last-but-one light off, at misreading 0.10: the walk stops at cut 24 with a slightly negative score: held.**
- **Last-but-one light off, at misreading 0.30: the same: held.**
- **First light off, at misreading 0.10: the walk stops at the isolate-off cut (cut 45): failed.** It stopped at cut 26 instead.
- **First light off, at misreading 0.30: the same isolate-off stop: failed.** It again stopped at cut 26.
- **For the last-but-one-off state, a later isolate-off cut is cheaper than the reported cut: held.**

Three of five predictions held.

## What it means

The first stopping cut does change when a different light voter is off, but not in the way we predicted. The walk still stops early, at a slightly negative two-part cut, and still misses a cheaper isolate-off cut. Next: the state with the heavy voter off, and a closer look at cut 26.

*Reproduce:* `python org_frontier/studies/sister_11110_states/derivation.py`, then `run.py --quick`, then `run.py --write`.
