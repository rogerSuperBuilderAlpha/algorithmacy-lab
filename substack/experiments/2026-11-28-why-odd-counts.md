# Why so many networks bind under exactly three of six numberings

*Earlier, six of nine small networks whose answer depended on numbering gave the "bound" answer under exactly three of the six ways to number three nodes. We tested a simple reason on 1,000 fresh networks. It explained all 29 such networks; two of seven predictions failed.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

When PyPhi has tied choices it takes the first state in its numbering, so renumbering the nodes can change the answer ([the numbering flag](2026-11-28-a-flag-for-the-numbering.md)). Why would the answer come
out "bound" for exactly half of the numberings so often?

## What we guessed

PyPhi compares two states by looking first at the highest-numbered node where they differ. Two tied states that differ in two nodes are therefore ordered by which of those two nodes is numbered first,
which splits the six numberings 3 against 3. States that differ in all three nodes are ordered by which node is numbered last, which gives three groups of two. We wrote down seven predictions
before running 1,000 fresh random three-node networks.

## What we found

- **58 of the 1,000 networks depend on numbering.** We had guessed between 25 and 70. Held.
- **All 29 that bind under exactly three numberings follow the "order of two nodes" pattern.** 29 of 29. Held, and these are half of the 58, as guessed.
- **Counts of two or four mostly follow a single node's position,** but only 25 of 28 followed the "last-numbered node" version we named, just under the 90% we asked for. Refuted, narrowly.
- **We guessed counts would only be 2, 3 or 4. One network had 5.** Refuted.
- No ties on the effect side, and each network took well under a second.
- After the fact (not a test): the three misses bind when one node is numbered first rather than last. Allowing any single node's position, 57 of the 58 fit a pattern; the one with 5 fits neither.

## What it means

Odd counts are not a coincidence: a tie between states that differ in two nodes splits the numberings exactly in half. This describes the patterns; it does not yet predict which networks are affected.

## Source

- Study: [org_frontier/studies/odd_counts_three_nodes/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/odd_counts_three_nodes)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/odd_counts_three_nodes/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/odd_counts_three_nodes/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/odd_counts_three_nodes/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
