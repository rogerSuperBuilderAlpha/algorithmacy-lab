# The tighter lists are used when one list names everyone

*A simple predictor of when to use the tighter of two overlapping lists was written down from two earlier cases and tested on 1,000 new three-node networks. All five predictions held.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

On three-node networks, the pairwise comparisons a state's default answer depends on can be read off two lists of people taken from the tied starting choices, with a three-part rule. If the lists do not share a person, pair across them. If each list has two people and they share one, the leftover pair is the one that matters. In any other overlap, use the tighter lists: the people who are "on" in *every* cheapest choice, not in *any* of them. In two earlier samples that tighter clause was used only twice, both times when one list named all three people. We had not tested that as a prediction on a new sample.

## What we guessed

We wrote that predictor down and tested it, together with the three-part rule itself, on 1,000 new three-node networks from a seed we had not used before. We guessed that the tighter lists would be used exactly when one of the two lists names all three people; that every overlap would be either that shape or the leftover-pair shape; that the three-part rule would still recover the comparisons that matter; that the cheapest choices would still be the ones with as few "on" people as possible; and that those comparisons would only ever form none, one pair, or two pairs sharing a person. Five predictions were fixed before the run.

## What we found

- **In every state, the cheapest choices are exactly the ones whose "on" people are as few as possible: 423 of 423.**
- **The three-part rule matches the true comparisons in every state: 423 of 423.**
- **The comparisons only ever form none, one pair, or two pairs sharing a person: 423 of 423.**
- **The tighter lists are used if and only if one of the two lists names all three people: 423 of 423.**
- **Every overlapping state is either that shape or the leftover-pair shape: 33 of 33.**

After the fact (not a test): of the 423 states, 390 used the ordinary two-list pairing, 31 used the leftover-pair clause, and 2 used the tighter lists. Those two are network 66 in state 4 and network 465 in state 1. In both, the non-binding list names all three people and the binding list names two; the tighter list shrinks the non-binding side to one person, and the two-list diagram then matches.

## What it means

On these three-node networks you can tell in advance which overlap rule to use: if one list names everyone, take the tighter lists; if two two-person lists share one person, take the leftover pair. We have not yet tested this on five-party setups.

## Source

- Study: [org_frontier/studies/when_intersection_fires/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/when_intersection_fires)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/when_intersection_fires/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/when_intersection_fires/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/when_intersection_fires/run.py --write`.
