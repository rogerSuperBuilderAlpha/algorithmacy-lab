# The leftover-set rule missed every overlapping case

*On 128 one-sided five-party setups, where the five parties are not interchangeable, the leftover-set rule finally had cases to test. It missed all of them. The simpler pairing rule, used when the two lists do not overlap, still matched, including a new five-party diagram that could not appear in earlier work.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In earlier work, the comparisons that decide a state's default answer could be read from two lists of people taken from the tied starting choices. When those lists shared a person, a leftover-set rule said: drop the people who appear on both lists, and pair everyone who is left on one list with everyone who is left on the other. On five-party count-only setups, that rule had no cases to test, because the five parties all follow the same rule and the two lists never overlapped. We wrote the same rule down again, before running any tables, and tested it on the 128 one-sided five-party rules from an earlier study, where the parties are not interchangeable. We also guessed that the leftover-set cases would actually appear, that some answers would change when the parties are numbered differently, and that a tighter clause would be used exactly when one list names all five parties.

## What we found

- **In every state we could score, the cheapest choices are exactly the ones whose "on" people are as few as possible: 171 of 171.**
- **The three-part rule matches the true comparisons in 163 of 171 states, not all of them.** The 163 matches are exactly the states where the two lists do not overlap. It missed all 8 states where the lists share someone.
- **The comparisons are an empty set or a complete two-group diagram in 165 of 171 states, not all of them.** Six of the eight overlapping states have a set of comparisons that is not a complete two-group diagram.
- **The tighter lists are used exactly when one list names all five and the other is a smaller nonempty list in 170 of 171 states, not all of them.** The one miss used the tighter lists when one list named four parties, not five, and the other list sat inside it. The rule then predicted no comparisons at all, but the true set was a four-cycle of pairs.
- **Every overlapping state is either a leftover-set overlap or a "one list names everyone" overlap in 7 of 8 states, not all of them.** The miss is the same four-and-two case.
- **Leftover-set overlaps did appear: 6 of them.** That is the test the earlier count-only family could not provide.
- **Some answers do change when the parties are numbered differently: 38 of 171 states.** 71 states are always yes under all 120 numberings, and 62 are always no.

All 128 setups were run. Every one of them had at least one state we could score. None of the 128 had a tie on the forward-looking side. The run took about 30 minutes with 3 workers.

After the fact, the first clause of the rule — pair across the two lists when they do not overlap — also produced six copies of a new diagram, three people against two. That diagram cannot appear with only three parties, and it did not appear in the earlier five-party count-only family. Those six were predicted correctly. The leftover-set clause was used in six states and matched none of them.

## What it means

The leftover-set idea needed a family where the parties are not interchangeable, and now it has one. On these 128 setups the leftover-set clause is used, and it does not read the true comparisons. When the two lists do not share anyone, the original pairing rule still holds, including the new three-against-two diagrams. The overlapping cases need a new reading.

## Source

- Study: [org_frontier/studies/exclusive_set_one_sided/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/exclusive_set_one_sided)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/exclusive_set_one_sided/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/exclusive_set_one_sided/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/exclusive_set_one_sided/run.py --write`.
