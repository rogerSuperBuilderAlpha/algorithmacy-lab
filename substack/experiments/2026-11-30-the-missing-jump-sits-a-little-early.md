# The missing jump sits a little early

*Algorithmacy Lab, foundations stream. Study: `org_frontier/studies/gap_step_10000/`.*

Last time, in a voting rule with a "3" voter and three "1" voters needing 4 votes, the "source on, every voter off" situation did not jump at either of the two table-based places at misreading 0.15. The ends of those two windows already showed that the cheapest cut changed in between. This time we measured that jump tightly. We did not predict a place in advance. Φ is computed exactly with IIT 4.0 in PyPhi. This lab is an open scientific harness around that theory: anyone can fork it and run the same checks.

## What we found

- The jump is at 0.4959085 to 0.4959090.
- The score multiplies by 3.99987, so by four.
- Before the jump the cheapest cut silences one of the "1" voters. After it, the full split is cheapest.
- The usual table place at this misreading is 0.4960177, so the jump sits a little early, by about 0.00011.

## What we predicted, and what happened

- **Jump size four: held.**
- **Cheapest cut is one low-weight voter, then the full split: held.**

Two of two predictions held.

## What we saw only after the run (post-hoc, not scored)

The score actually falls a little between the left end of the wide window (0.000807) and just below the jump (0.000715), then jumps to 0.002861. That is why the wide-window change looked like 3.53 times, not four. We did not write a formula for why this jump sits early, or why the same noise level also made the "source off, every voter on" jump sit early (by a smaller amount) last time.

## What it means

The jump that the overall score hid, and that the two table formulas missed, is a clean jump of four, just short of the usual place. Next: a table-based account of that early offset, tested at new noise levels.

*Reproduce:* `python org_frontier/studies/gap_step_10000/run.py --quick`, then `run.py --write`.
