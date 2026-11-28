# A second XOR rule almost always saves the setup. It held on fresh ones.

*Last time we noticed, after the fact, that connected setups with two or more XOR rules almost never fall
apart. That was a guess from data we had already used. We wrote down our predictions and tested it on fresh
setups. It held at four parties and mostly held at five.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In [the last study](2026-11-28-parity-nonbinder-anatomy.md) we looked at the connected setups with an XOR
rule that still fall apart. Four of our five guesses about them were wrong. A count we made afterwards stood
out: with one XOR rule, 25 of 108 fell apart; with two or more, only 2 of 49. A pattern found after the fact is
only a guess, so we tested it.

## What we ran

We drew new random setups where each party reads two others through a random yes/no rule: 900 with four
parties and 450 with five, using new random seeds. Before running, we pushed five numeric predictions. Every
setup was scored under the software's two possible tie choices. One caveat: we ran a 40-setup quick check
first to test the script. It showed only how many setups had how many XOR rules, not any scores, and changed
no prediction.

## What we found

- **Four parties: a second XOR rule always saved it.** All 49 connected setups with two or more XOR rules hung
  together. With exactly one XOR rule, 116 of 130 did (89%).
- **Five parties: nearly always.** 13 of 15 setups with two or more XOR rules hung together (87%), against 40
  of 57 with exactly one (70%).
- **Together: 62 of 64.** We had predicted at most 4 failures. Four of the five predictions held.
- **One prediction failed on a technicality.** We predicted at least 20 setups with two or more XOR rules at
  five parties. Only 15 turned up, so the prediction is recorded as refuted, even though the share it asked for
  (at least 85%) was met.

## Reading both studies together

Adding the setups from the last study, setups with two or more XOR rules hung together in 109 of 113 cases.
All four failures were at five parties and had exactly two XOR rules. Setups with exactly one XOR rule hung
together in 239 of 295. This is a sum of two studies, not a new test.

## What it means

A second XOR rule makes falling apart rare, not impossible, and the five-party exceptions are still there. This
is a statement about how often it happens in random setups. We do not yet know why a second XOR rule helps.

## Source

- Study: [org_frontier/studies/second_parity_holdout/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/second_parity_holdout)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/second_parity_holdout/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/second_parity_holdout/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/second_parity_holdout/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
