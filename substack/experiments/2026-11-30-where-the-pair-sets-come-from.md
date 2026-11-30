# Where the five shapes of a state's pair set come from

*Earlier we found that whether a small four-party setup hangs together under a given numbering depends, state by state, on at most a handful of comparisons of the form "party a is numbered before party b", and that those comparisons only ever form five shapes. We asked why. A simple rule, written down from 128 old setups and tested on 548 new ones, held for 858 of 864 states and failed for six.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

For some four-party setups, PyPhi's default answer depends on how the parties are numbered, because a tie is broken by taking the lowest-numbered choice. In a previous study, each state's answer depended on a small set of pairwise comparisons, and those sets came in only five shapes: none, one pair, two pairs that share a party, one party compared with the other three, or a four-party loop. We had no reason for that short list, and no way to tell from the tied choices which setups would depend on numbering.

## What we guessed

Each tied choice is a pattern of which parties are on or off. Some of those patterns are "cheapest" under at least one numbering (they can be the lowest-numbered tied choice). We grouped the parties that appear as "on" in a cheapest binding choice, and the parties that appear as "on" in a cheapest non-binding choice. We guessed that the comparisons that matter are exactly every pairing of one party from the first list with one party from the second, that the two lists never share a party, and that a setup depends on numbering only when some state has both lists non-empty. We learned the rule on 128 setups, wrote down six predictions, and tested them on the 548 setups we had not used. This is a reading of stored PyPhi tables; there was no new PyPhi run.

## What we found

- **In every state, the cheapest choices are exactly the ones whose "on" parties are as few as possible: 864 of 864.**
- **The two lists of parties were disjoint in 858 of 864 states, not in all of them.** That prediction is refuted.
- **In those same 858 states, the comparisons that matter are exactly every pairing across the two lists.** In the other six, that pairing-rule produced extra comparisons that the state does not actually use. That prediction is refuted too.
- **Every setup that has a state bound under all 24 numberings is itself bound under all 24: 336 of 336.**
- **Every setup whose default answer depends on numbering has at least one state with both lists non-empty: 78 of 78.**
- **Every setup with no always-bound state and no both-lists state is unbound under all 24 numberings, counting only states that have a real tie: 134 of 134.**

After the fact (not a test): in the six states where the lists share a party, using the parties that are "on" in *every* cheapest binding choice, and in *every* cheapest non-binding choice, instead of the parties that are "on" in *any* of them, matches the true comparisons in all six. Combined with the original rule for the 858, this repaired reading matches 864 of 864. The six states are four "one against three" stars and two loops. Also, four of the 134 setups have no real tie at all in their binding state; they are bound under every numbering once those states are counted.

The five shapes are just the complete two-list diagrams you can draw with four parties. That is the reason the earlier study saw no other shapes — with the caveat that six states need the tighter, "on in every cheapest choice" lists.

## What it means

Most of the time you can read the comparisons that matter, and whether numbering can change the answer, straight off the tied choices: make two lists of parties and pair across them. The six exceptions show that this reading is not yet complete. We have not tested it on three-party or five-party setups.

## Source

- Study: [org_frontier/studies/why_five_shapes/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/why_five_shapes)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_five_shapes/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/why_five_shapes/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/why_five_shapes/run.py --write`.
The analysis harness is an AI assistant working around IIT 4.0 and PyPhi in the open repo; the numbers are
PyPhi's.
