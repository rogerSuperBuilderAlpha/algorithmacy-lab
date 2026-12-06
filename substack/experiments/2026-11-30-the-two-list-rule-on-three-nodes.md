# The two-list rule for a state's pair set is not the same on three-node networks

*A reading that, after a repair, matched all 864 four-party states was written down and tested on three-node networks. The cheapest-choice part held. The two-list part missed 47 of 502 states.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In a four-party study we found that the pairwise comparisons a state's default answer depends on can usually be read off two lists of parties, taken from the tied starting choices: pair every party that is "on" in a cheapest binding choice with every party that is "on" in a cheapest non-binding choice. That reading failed for six states where the two lists shared a party. After the fact, using the parties that are "on" in *every* cheapest choice on each side, instead of *any* of them, repaired those six. We had not tested either version on a different kind of network.

## What we guessed

We wrote the repaired, two-clause rule down and tested it on the same 58 plus 1,000 three-node networks used in an earlier study, this time storing the full tie tables. We guessed that the cheapest choices would still be the ones with as few "on" people as possible; that the two lists would not share a person; that the two-clause rule would recover the comparisons that matter; that those comparisons would only ever form an empty set, one pair, or two pairs sharing a person; and that whether a network's default answer depends on numbering could still be read off whether some state has both lists non-empty. Seven predictions were fixed before the run.

## What we found

- **In every state, the cheapest choices are exactly the ones whose "on" people are as few as possible: 502 of 502.**
- **The two lists were disjoint in 454 of 502 states, not in all of them.** That prediction is refuted.
- **The two-clause rule matches the true comparisons in 455 of 502 states, not in all of them.** It gets every disjoint case and one of the 48 overlapping cases. That prediction is refuted too.
- **The comparisons only ever form none, one pair, or two pairs sharing a person: 502 of 502.**
- **Every network whose default answer depends on numbering (counting only states with a real tie) has at least one state with both lists non-empty: 170 of 170.**
- **Every network that has a state bound under all 6 numberings is itself bound under all 6: 190 of 190.**
- **Every network with no always-bound state and no both-lists state is unbound under all 6, counting only states that have a real tie: 698 of 698.**

After the fact (not a test): in 47 of the 48 overlapping states, each list names two people and the lists share one person. The comparison that actually matters is the pair of people who are *not* shared. The "on in every cheapest choice" repair does not change the lists in those 47, because each side has only one cheapest pattern. The one overlapping state the two-clause rule does get is a different shape: one list names all three people, the tighter list shrinks it, and the two-list diagram then matches.

The first run crashed on an overlap because of a programming error (`frozenset` and `set.intersection`). The runner was patched for that crash only, and the numbers above are from the patched run. The written predictions were not changed.

## What it means

You can still read the cheapest tied choices, and the short list of three-node shapes, the same way as before. You cannot assume that the two-list repair that finished the four-party story will finish this one. When the lists share a person on these three-node networks, the pair that matters is usually the two people left over. We have not tested that new reading on a fresh family, and we have not yet tried five-party setups.

## Source

- Study: [org_frontier/studies/two_clause_three_nodes/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/two_clause_three_nodes)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/two_clause_three_nodes/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/two_clause_three_nodes/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/two_clause_three_nodes/run.py --write`.
