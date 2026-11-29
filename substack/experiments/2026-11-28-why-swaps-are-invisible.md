# Why swapping two parties changes nothing

*In a small group of four parties and one mediator, swapping the numbers of two parties sometimes leaves the "bound" answer unchanged, even though it moves the tied choices around. We tested a simple reason on 548 new setups, and all eight predictions held.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

Earlier we found that the answer for some setups depends on how the four parties are numbered, and that for a few of them swapping two particular parties leaves the answer unchanged. We had no reason for that.

## What we guessed

Some states have ties, and PyPhi breaks a tie by taking the lowest-numbered choice. We guessed that for each such state, whether the setup comes out "bound" depends only on a few comparisons of the form
"party a is numbered before party b", and that a swap leaves the answer alone because it just shuffles those comparisons among themselves. We looked at 128 setups first, then wrote down eight predictions
and tested them on the 548 setups we had not used.

## What we found

- **Every state depends on a small, uniquely determined set of comparisons: 864 of 864**, never more than four.
- **98% of states fit one of nine patterns** we had seen before (we asked for 95%). The other 16 states were three new patterns.
- **78 of the 548 setups depend on numbering,** exactly the number we expected from the totals.
- **Every swap that leaves a setup's answer unchanged also leaves every single state's answer unchanged: 190 of 190,** and each swap maps that state's set of comparisons onto itself, again 190 of 190.
- No setup had ties on the effect side, and the average run took 7.8 seconds.
- After the fact (not a test): the sets of comparisons are always one of five shapes: none, one pair, two pairs sharing a party, one party against the other three, or a four-party loop. Over 864 states, 678 need none (always or never bound), 4 one pair, 24 two, 102 a "one against three" star and 56 a loop.

## What it means

The swap is invisible because each state only looks at comparisons that the swap rearranges among themselves. This explains the pattern, but not why only five shapes appear or which setups depend on numbering at all.

## Source

- Study: [org_frontier/studies/state_pattern_shapes/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/state_pattern_shapes)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/state_pattern_shapes/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/state_pattern_shapes/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/state_pattern_shapes/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
