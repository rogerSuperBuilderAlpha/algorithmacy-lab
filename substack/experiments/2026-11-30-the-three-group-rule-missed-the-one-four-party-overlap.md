# The three-group rule missed the one four-party overlap, and added two extra pairs

*A rule written for five-party setups was tested on a new family: 128 four-party setups, with new measurements. When the two lists of people did not overlap, the rule still matched, in all 182 such cases. There was one case where the lists did overlap, and the rule missed it: it kept every true comparison and added two extra ones. No case appeared in which one list sat inside the other, so that special reading was not tested.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In earlier work on five-party setups, the comparisons that decide a state's default answer could be read from two lists of people. A single three-group rule — split the people into those only on the first list, those only on the second, and those on both, and compare across those groups — recovered four of eight overlapping cases, including one where one list sat inside the other, and it still matched every case where the lists did not overlap. On the four misses it kept every true comparison and added extra ones. That rule had not been tested on a different family. We wrote the predictions down first, then measured 128 four-party setups in which each person is pivotal at exactly one of the two "everyone off" or "everyone on" starting points. Those measurements were new.

## What we found

- **The three-group rule missed the one overlapping case.** The two lists were {0, 1, 2} and {0, 2, 3}. The rule predicted five comparisons. The true set was the three comparisons of person 3 with persons 0, 1, and 2. The two extras were {0, 1} and {1, 2}.
- **It still matched all 182 cases whose two lists do not overlap.**
- **Across all 183 states we could score, it matched 182 of 183.**
- **No case appeared in which one list sat inside the other**, so that special reading was not tested on this family.
- **The one miss kept every true comparison and added extras**, the same pattern as the four five-party misses.

The 128 setups were the seed-0 one-sided four-party sample used in earlier tie-break work. None of them had a tie on the effect side. The run took 276 seconds on two workers. The predictions were committed before the run.

## What it means

Moving the three-group rule to a four-party family did not break the cases where the two lists are separate. It also did not fix the overlapping cases: the one overlap this family produced was a miss of the same kind as before. The reading for when one list sits inside the other still needs a family that actually has such a case.
