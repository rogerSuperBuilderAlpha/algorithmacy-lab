# When the two lists share a person, the leftover pair is the one that matters

*A repaired reading of overlapping lists, written down from 47 missed cases in an earlier three-node study, was tested on 1,000 new networks. All six predictions held, including the new leftover-pair clause in all 31 states where it applied.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In a four-party study, the pairwise comparisons a state's default answer depends on could usually be read off two lists of people taken from the tied starting choices. When those lists shared a person, a tighter reading — the people who are "on" in *every* cheapest choice, not in *any* of them — repaired the misses. We then tested that two-list rule on three-node networks. It missed 47 of 502 states. In those 47, each list named two people and the lists shared one person, and the comparison that actually mattered was the pair of people who were *not* shared. That leftover-pair reading was noticed after the fact. We had not tested it on a new sample.

## What we guessed

We wrote a three-part rule down and tested it on 1,000 new three-node networks, drawn from a seed we had not used before. If the two lists do not share a person, pair across them. If each list has two people and they share one, the comparison that matters is the leftover pair. In any other overlap, use the tighter "on in every cheapest choice" lists. We also guessed that the cheapest choices would still be the ones with as few "on" people as possible, that the comparisons would only ever form none, one pair, or two pairs sharing a person, and that whether a network's default answer depends on numbering could still be read off whether some state has both lists non-empty. Six predictions were fixed before the run.

## What we found

- **In every state, the cheapest choices are exactly the ones whose "on" people are as few as possible: 416 of 416.**
- **The three-part rule matches the true comparisons in every state: 416 of 416.**
- **The comparisons only ever form none, one pair, or two pairs sharing a person: 416 of 416.**
- **Every network whose default answer depends on numbering (counting only states with a real tie) has at least one state with both lists non-empty: 118 of 118.**
- **Every network that has a state bound under all 6 numberings is itself bound under all 6: 181 of 181.**
- **Every network with no always-bound state and no both-lists state is unbound under all 6, counting only states that have a real tie: 701 of 701.**

After the fact (not a test): of the 416 states, 384 used the ordinary two-list pairing, 31 used the leftover-pair clause, and 1 used the tighter lists. That one leftover overlap is the same shape we had seen once before: one list names all three people, the tighter list shrinks it, and the two-list diagram then matches.

## What it means

On three-node networks, you can read the comparisons that matter from the tied choices with this three-part rule, including the cases where the two lists share a person. We have not yet tested it on five-party setups, where a new shape of diagram should be possible if the same idea is right.

## Source

- Study: [org_frontier/studies/nonshared_pair_three_nodes/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/nonshared_pair_three_nodes)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/nonshared_pair_three_nodes/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/nonshared_pair_three_nodes/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/nonshared_pair_three_nodes/run.py --write`.
