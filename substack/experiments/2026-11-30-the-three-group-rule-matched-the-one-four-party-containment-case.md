# The three-group rule matched the one four-party containment case, and missed two overlaps

*The first four-party sample had one overlapping miss and no case where one list of people sat inside the other, so that special reading of the three-group rule was not tested. We wrote the predictions down first, then measured a fresh sample of 128 four-party setups that shares no setups with the old sample. This time one list-inside-the-other case did appear, and the rule matched it. It still missed the other two overlapping cases, keeping every true comparison and adding the same two extras as before. It still matched every case where the two lists did not overlap.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

A three-group rule — split the people into those only on the first list, those only on the second, and those on both, and compare across those groups — had been scored on 128 four-party setups drawn with one seed. It matched all 182 cases where the lists did not overlap and missed the one overlapping case, adding two extra comparisons. No case had one list sitting inside the other. We wrote the predictions down first, then measured a fresh sample of 128 four-party setups drawn in the same way but with a different seed. The two samples share no setups. Those measurements were new.

## What we found

- **The three-group rule matched 1 of 3 overlapping cases.** That match is also the one case where one list sits inside the other: setup 1074036352, in the state where everyone is on. One list, {0, 1, 2}, sits inside the other, {0, 1, 2, 3}, and both the rule and the true set give the same three comparisons: {0,3}, {1,3}, and {2,3}.
- **It still matched all 174 cases whose two lists do not overlap.**
- **Across all 177 states we could score, it matched 175 of 177.**
- **Both misses kept every true comparison and added extras.** They are setup 1484749440 with everyone on, and setup 3493299583 with the four parties on and the mediator off. In both, the two lists are {0, 1, 2} and {0, 2, 3} — the same lists as the miss in the earlier four-party sample — and the rule adds {0,1} and {1,2}.

The 128 setups were drawn with seed 1. None of them had a tie on the effect side. The run took 146 seconds on four workers. The predictions were committed before the run.

## What it means

A blind test on a fresh four-party sample still leaves the non-overlapping cases intact. A list-inside-the-other case finally appeared in this family, and the rule read that one case correctly. It is still not a reliable reading of overlapping lists that do not nest: the two such cases here missed in the same way as the earlier four-party miss. One successful nested case is not a broad test of that reading.
