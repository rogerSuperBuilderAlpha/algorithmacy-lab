# The odd network out is two simple patterns stacked together

*One small network gave the "bound" answer under five of six ways to number its three nodes, which our earlier explanation could not describe. It turns out to be two simple patterns added together. All six predictions held.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

Last time ([why odd counts](2026-11-28-why-odd-counts.md)) almost every network whose answer depends on numbering followed a simple pattern: it bound if one node came before another, or if one node sat in a particular
position. One network, number 582, did not: it bound under five of the six numberings.

## What we guessed

PyPhi's answer for a network is "bound" if any state's pick is bound. Each state with tied choices might have its own simple pattern, and a network with two such states would show the union of two patterns, which
can give five. We wrote down six predictions and tested them on the 58 networks from before plus 1,000 new ones.

## What we found

- **Every state's pattern was simple: 116 of 116.** We had asked for at least 95%.
- **Network 582 has two states with their own patterns:** "node 1 comes before node 0" (3 of the 6 numberings) and "node 2 is not in the top position" (4 of 6). Together they cover 5 of 6.
- **The only two networks that did not fit the single-pattern description (582 and one new network) both have two such states,** and all 104 networks with just one such state fit it.
- 52 of the 1,000 new networks depend on numbering, inside the 25 to 70 we guessed, and no network had ties on the effect side.
- After the fact (not a test): the new network that did not fit is the same shape as 582, and four more two-state networks happen to still fit one pattern.

## What it means

Numbering dependence at three nodes is built from small pieces, one per tied state. This explains the shape of the pattern. It does not yet say which networks will have it.

## Source

- Study: [org_frontier/studies/three_node_state_patterns/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/three_node_state_patterns)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/three_node_state_patterns/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/three_node_state_patterns/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/three_node_state_patterns/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
