# One run per setup is enough to know what every renumbering of the voters will give

*Last time we found that PyPhi's default verdict can change when the voters are renumbered. This time we asked whether
we can predict that change without running anything again. We can: from a single numbering, the other 23 were
predicted correctly in all 1,152 of 1,152 checks. Five of six predictions held, one was refuted.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the last study](2026-11-28-the-default-pick.md) PyPhi's default, when several states tie, was the lowest-numbered
one. Because of that, renumbering the voters flipped the default verdict in 12 of 48 groups. What sets those groups apart?

## What we ran

For a mediator and four voters who copy it, we took all 128 groups of final rules that have no symmetry and hang together
under some tie choice. For each we ran PyPhi once, in one numbering, and wrote down every tied state and the Φ of each
choice (4,608 PyPhi calls in all). Then we predicted the result for each of the 24 ways of numbering the voters by moving
the states around and picking the lowest-numbered tied state again. We compared those predictions with the 1,152 results
we had already computed directly. Six predictions were written first.

## What we found

- **The prediction is exact.** All 1,152 predicted verdicts matched, and so did every Φ value to six decimals. For each of
  the 48 groups the predicted count of numberings that hang together matched too.
- **Every group hangs together only through lucky ties.** In all 128 groups, every state that hangs together has some
  tie choices that do and some that do not. None has a state where all choices hang together. The 12 numbering-sensitive
  groups all had such mixed states, and so did the 10 that never hang together by default.
- **Over all 128 groups:** 64 hang together by default under every numbering, 26 under some (the numbering-sensitive
  ones) and 38 under none. We had predicted 18 to 36 groups in the last category, so that prediction was refuted.
- **An even number, always.** The number of numberings that hang together by default was even in 128 of 128 groups
  (0, 4, 8, 10, 12, 14 or 24). We guessed this from the 48 earlier counts and it held for all 128, but we do not yet know why.

## After the fact

By our own reckoning, checking all 24 numberings the slow way would have needed 24 times as many PyPhi calls (110,592).
That is an inference, not something we measured.

## What it means

Whether a result holds "by default" is a bookkeeping question that one run can answer for every numbering. It is safer
to report the luckiest and unluckiest outcomes, which never depend on numbering. We still do not know why the counts are
always even, or what makes 38 groups fail under every numbering.

## Source

- Study: [org_frontier/studies/numbering_anatomy/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/numbering_anatomy)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/numbering_anatomy/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/numbering_anatomy/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/numbering_anatomy/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
