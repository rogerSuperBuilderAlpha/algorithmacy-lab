# The leftover-set rule had no cases to test

*A generalization of the leftover-pair rule was written down in advance and tested on all 62 five-party count-only setups. The rule itself matched, but the new leftover-set clause never came up, because in this family the two lists never overlapped.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In earlier three-node studies, the comparisons that decide a state's default answer could be read from two lists of people taken from the tied starting choices. When those lists shared a person, the comparison that mattered was the leftover pair: the people who appear on one list but not the other. We asked whether that idea still works when the lists can be larger than two people, on a family of five-party setups where a shared source turns on or off based only on how many of the five parties are on. We wrote the leftover-set rule down before running any of those five-party tables: if both leftover groups are nonempty, pair every person in one leftover group with every person in the other. We also guessed that the same three-part rule would still match the true comparisons, that those comparisons would always form a complete two-group diagram (or none at all), and that the tighter "on in every cheapest choice" lists would be used exactly when one list names all five parties.

## What we found

- **In every state we could score, the cheapest choices are exactly the ones whose "on" people are as few as possible: 104 of 104.**
- **The three-part rule matches the true comparisons in every such state: 104 of 104.**
- **The comparisons are always "none at all": 104 of 104.** Every one of these states gives the same yes-or-no answer under all 120 ways of numbering the five parties, so there are no pairwise comparisons to read off. 78 states are always yes; 26 are always no.
- **The tighter lists are used exactly when one list names all five and the other is a smaller nonempty list: 104 of 104.** In fact that situation never occurred. A first count said 90 of 104 because of a typo in the scoring program, which treated 14 states with one empty list and one full list as if they counted. They do not, under the rule as written. After fixing the typo, and without rerunning any of the tables, the count is 104 of 104.
- **Every overlapping state is either a leftover-set overlap or a "one list names everyone" overlap.** This held only in a vacuous sense: there were no overlapping states at all. The leftover-set clause was never used.

All 62 setups were run. 44 of them had at least one state we could score; 18 had none. None of the 62 had a tie on the forward-looking side. The run took about 40 minutes with 4 workers.

## What it means

On these five-party count-only setups, the three-part rule matches, but it never has to use the new leftover-set clause, because the five parties all follow the same rule. Numbering them differently does not change the answer, and the two lists never both have people on them at once. The leftover-set idea still needs a test on setups where the parties are not interchangeable.

## Source

- Study: [org_frontier/studies/exclusive_set_five_party/](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/tree/main/org_frontier/studies/exclusive_set_five_party)
- Predictions: [hypotheses.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/exclusive_set_five_party/hypotheses.md)
- Results: [FINDINGS.md](https://github.com/rogerSuperBuilderAlpha/algorithmacy-lab/blob/main/org_frontier/studies/exclusive_set_five_party/FINDINGS.md)

Run it: `python3 tools/start.py`, then `python org_frontier/studies/exclusive_set_five_party/run.py --write`.
