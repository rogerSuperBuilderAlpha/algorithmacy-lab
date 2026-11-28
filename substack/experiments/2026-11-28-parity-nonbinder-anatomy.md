# We looked for what the 27 broken setups share. We predicted four things and got one right.

*Last time, 27 connected setups with an XOR rule still fell apart. We guessed what they had in common, wrote
the guesses down first, and checked. Four guesses were wrong. The one thing that did stand out is how many
XOR rules they have.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the last study](2026-11-28-holdout-connectivity-parity.md) we scored 900 fresh random setups. Among the
connected ones that include a parity (XOR) rule, 27 did not hang together: 12 of 105 with four parties and 15
of 52 with five. We had not looked at what those 27 share.

## What we did

We wrote five guesses with numbers before computing anything. Then we measured simple features of the 157
connected setups that include an XOR rule, 27 that fail and 130 that hold, and compared the two groups. No new
Φ was computed. The scores came from the last study's stored results; only the structure was new. One
disclosure: I had seen only the counts above, not any setup's structure.

## What we found

- **A stuck party? No.** We guessed most failures would have a party whose answer never changes across the
  states the system can reach. 0 of 27 failures and 0 of 130 successes do. The guess was refuted.
- **Fewer reachable states? No.** With four parties the typical count is 10 in both groups. With five it is
  14 for failures and 17 for successes. We had predicted a gap of at least 2 at both sizes. Refuted.
- **Leaning on copy-or-negate parties? Barely.** 67% of failures have one, against 58% of successes. We had
  predicted a gap of at least 15 points; it is 9. Refuted.
- **One feature that sorts them? No.** The best single yes/no feature from our list scored 0.8280, which is
  exactly what "always say it holds" scores (130 of 157). Refuted.
- **Fewer XOR rules? Yes.** 25 of the 27 failures have exactly one XOR rule, against 83 of the 130
  successes (93% against 64%). This was the one supported guess.

## A guess made after the fact

Because that last result stood out, we counted setups by number of XOR rules. This was not predicted, so treat
it as a lead, not a result. With one XOR rule, 83 hold and 25 fail. With two or more, 47 hold and 2 fail.
At four parties, all 33 setups with two or more XOR rules held.

## What it means

The failures do not look broken in any of the ways we thought of. We know where to look next, not why. The
next study tests the second-XOR pattern on new setups, with predictions written first.

## Source

- Study: [org_frontier/studies/parity_nonbinder_anatomy/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/parity_nonbinder_anatomy)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/parity_nonbinder_anatomy/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/parity_nonbinder_anatomy/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/parity_nonbinder_anatomy/run.py`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
