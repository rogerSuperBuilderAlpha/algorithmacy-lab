# A fourth listener: the step holds, unless nobody reads it

*Two predictions held and one failed. The failure is the more interesting part.*

## The question

In the three-platform group where everyone needs everyone, each added listener raised the whole system's score by a fixed step: exactly 1 for "needs both" listeners,
about 0.415 for "needs either" listeners. We noticed that step after the fact, so a fourth listener is a real test. There are only three platforms, so we
tried two places for it: a second listener on the first platform, and a listener of the shared party.

## What we ran

Both placements, with both rules, measured over the whole eight-part system with everything on. The score is integrated information Φ (IIT 4.0, computed exactly with
PyPhi). It is not a claim that anything is alive or aware. The predictions were written down before the run, and nothing was looked at first.

## What we found

- Second listener on the first platform: the step held exactly. "Needs both" gave 4.000000; "needs either" gave 1.660150, which is four times 0.415037.
- A listener of the shared party: we predicted the same step. Instead the whole system scored exactly 0 for both rules.
- Likely reason, not tested: nothing reads that listener, while every other listener is read by its platform. A part that nothing reads can be cut off without losing anything.

We only measured the state where everything is on. For one to three listeners that state gave the highest score, but we did not check that for four.

One more thing we should have said earlier: in these systems each platform also reads its own listener, so the listeners are part of the platforms' rules, not just
watchers.

## What it means

The step is a property of listeners that something reads. We have not tested what happens when something reads the listener of the shared party.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listeners_matching_four/`](../../org_frontier/studies/listeners_matching_four/), with the predictions in `hypotheses.md` and the numbers in `results/results.json`.
