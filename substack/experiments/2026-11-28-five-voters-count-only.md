# With five voters, 14 of 62 count-only rules never hang together, four more than the four-voter pattern predicted

*Four voters taught us which "just count the yeses" rules fall apart. We wrote down what that predicts for five voters, then checked
it against numbers the lab already had. Four of six predictions held and two were wrong.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

Here the voters all copy a mediator, and the mediator's next value depends only on how many voters said yes. That gives 62 rules
that are not constant. With four voters, 24 of 30 such rules hung together under some way of breaking ties, and the six that did not were
the ones that split cleanly in two: "at least two", "at least three", "exactly two" and their opposites. What happens with five?

## What we predicted, and what we found

No new PyPhi runs: the 62 rules were scored in an earlier study, and we only wrote the predictions first.

- **How many hang together: held.** We said between 44 and 56. It was 48 of 62.
- **The middle rules fall apart: held.** The 10 rules built like the four-voter ones ("at least 2, 3 or 4", "exactly 2 or 3" and their
  opposites) all fail, 10 of 10.
- **Only those fall apart: wrong.** Four more rules fail too (written as outputs for 0 to 5 yeses: 001011, 001100, 110011, 110100). So 14 fail and 48 hold together.
- **The extremes hang together: held.** All yes, any yes, none yes and not-all-yes all do, at the same scores as before.
- **Mirror-image rules agree on the best case: held.** Swap every yes and no and reverse the count, and the best-case Φ is the same in 62 of 62.
- **Mirror-image rules agree under PyPhi's default: wrong.** The default gave the same Φ in only 46 of 62. In 6 of the 8 differing pairs one
  rule hangs together by default and its mirror image does not.

## After the fact

The 16 rules that differ sit in 8 pairs. The likely reason is that swapping yes and no reverses the order of the states, and PyPhi's default breaks ties
by taking the first one in that order. We did not test this. We also cannot yet explain why the four extra rules fail.

## What it means

The four-voter pattern was a good guide but not the whole story. And the same tie-breaking quirk we found earlier shows up again:
two descriptions of the same network can get different default answers.

## Source

- Study: [org_frontier/studies/five_count_profiles/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/five_count_profiles)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/five_count_profiles/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/five_count_profiles/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/five_count_profiles/score.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
