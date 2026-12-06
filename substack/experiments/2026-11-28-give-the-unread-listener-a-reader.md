# Give the unread listener a reader

*We guessed why an unread listener scores zero. The guess held, but the numbers we predicted for the fix were half wrong.*

## The question

Last time a listener of the shared party, which nobody reads, made the whole system score exactly zero. We said the likely reason was that nobody reads it. Here we test that
by letting either the first platform or the shared party read it.

## What we ran

Four systems: two possible readers, and "needs both" or "needs either" for the other three listeners. All with everything on, scored over the whole eight-part system. The score is integrated
information Φ (IIT 4.0, computed exactly with PyPhi). It is not a claim that anything is alive or aware. The predictions were written down first, and nothing was looked at before the run.

## What we found

- A reader removes the zero in all four systems, as predicted. Either reader gives exactly the same numbers.
- With "needs both" the score is exactly 4, as predicted: three listeners give 3 and this one adds 1.
- With "needs either" the score is 1.245112, not the 2.245112 we predicted. That is exactly the three-listener score (three times 0.415037): this listener adds nothing.
- Noticed afterwards, not predicted: so the unread-then-read listener adds 1 in one case and nothing in the other. We do not know why.

## What it means

"Nobody reads it" was a good explanation of the zero, but the step each listener adds is not simply one fixed amount per listener. It depended on the rule of the other listeners here. We only looked at the state with everything on, and at two ways of reading.

## Reproduce it

Everything is in the lab repo at
[`org_frontier/studies/listeners_matching_reader/`](../../org_frontier/studies/listeners_matching_reader/), with the predictions in `hypotheses.md` and the numbers in `results/results.json`.
