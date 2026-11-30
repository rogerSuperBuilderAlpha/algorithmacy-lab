# A three-group rule recovered four of the eight overlapping cases, including the one the old rule missed

*The leftover-set rule missed every overlapping case on 128 one-sided five-party setups. We wrote a single three-group rule after reading those eight published cases, and scored it on the same published tables, with no new runs. It matched four of the eight, including the four-and-two case the old rule got wrong, and it still matched every case where the two lists do not overlap. On the other four it added pairs that are not in the true set.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In earlier work, the comparisons that decide a state's default answer could be read from two lists of people. When those lists did not share anyone, pairing people across the two lists still matched. When they did share someone, dropping the shared people and pairing everyone left missed all eight such states. One of those eight was a four-and-two case: one list sat inside the other, the old rule predicted no comparisons at all, and the true set was a four-cycle of pairs. We wrote a single new rule before scoring it: split the people into those only on the first list, those only on the second, and those on both, and take every pair that joins two of those three groups. When the lists do not overlap, this is the old pairing rule. When one list sits inside the other, it pairs the leftover of the larger list with the smaller list. We had already looked at the eight published overlapping records when we wrote the rule down, and we said so. We then scored it on the 171 published states. There were no new PyPhi runs.

## What we found

- **The three-group rule matches the true comparisons in 4 of 8 overlapping states, not all of them.** One of the four matches is the four-and-two case that the old rule missed.
- **It still matches all 163 states whose two lists do not overlap.**
- **Across all 171 states we could score, it matches 167 of 171, not all of them.** The four misses are the same four overlapping states.
- **A single rule covers every state we scored.** There is no separate tighter clause.

After the fact, in all four misses the three-group rule kept every true pair and added extra pairs that are not in the true set (two, one, two, and two extra pairs). It never dropped a true pair.

## What it means

The three-group rule gets back the four-and-two case, and three other overlapping cases, without breaking the non-overlapping ones. It is not the full reading of the eight overlapping states. The four misses, where the rule adds pairs that do not belong, still need a tighter account.

## Source

- Study: [org_frontier/studies/revised_exclusive_set/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/revised_exclusive_set)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/revised_exclusive_set/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/revised_exclusive_set/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/revised_exclusive_set/score.py --write`.
