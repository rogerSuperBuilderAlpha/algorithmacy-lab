# The three-group rule matched one of ten fresh overlapping cases

*The earlier test of this rule was not blind: the rule had been written after the eight published overlapping cases were already in view. We tested it on a new sample of 128 five-party setups, with new measurements, that shares no setups with the old sample. The rule still matched every case where the two lists of people did not overlap, all 155 of them. It matched only one of the ten new overlapping cases. And in one of the nine misses, it did something it had not done before: it dropped a true comparison, not only added extras.*

## The question

This lab asks whether a coordination setup hangs together as a whole or splits into parts. It answers with
integrated information, Φ, from IIT 4.0, computed exactly with the PyPhi software. Φ above zero means no cut
separates the parts without losing something. It measures structure, not life or awareness.

In earlier work, a single three-group rule — split the people into those only on the first list, those only on the second, and those on both, and compare across those groups — recovered four of eight overlapping cases on one sample of five-party setups, and it still matched every case where the lists did not overlap. On the four misses it kept every true comparison and added extra ones. Those eight records had already been opened when the rule was written. We wrote the predictions down first, then measured a fresh sample of 128 five-party setups drawn in the same way but with a different seed. The two samples share no setups. Those measurements were new.

## What we found

- **The three-group rule matched 1 of 10 overlapping cases.** The match is setup 2254909335 in the state where the five parties are on and the mediator is off. One list, {0, 2}, sits inside the other, {0, 1, 2, 3, 4}, and both the rule and the true set give the same six comparisons.
- **It still matched all 155 cases whose two lists do not overlap.**
- **Across all 165 states we could score, it matched 156 of 165.**
- **Eight of the nine misses kept every true comparison and added extras.** The ninth did not. In setup 1753521664, in the state where everyone is on, the true comparisons are {0,1}, {0,2}, {1,2}, {1,3}, and {3,4}. The rule dropped {1,3} and added {0,3}, {0,4}, {1,4}, and {2,3}.

The 128 setups were drawn with seed 1. None of them had a tie on the effect side. The run took 1,163 seconds on four workers. The predictions were committed before the run.

## What it means

A blind test on a fresh sample leaves the non-overlapping cases intact and does not rescue the overlapping ones. The rule is not a reliable reading of overlapping lists, and the earlier pattern — misses only add extra comparisons — is not always true.
