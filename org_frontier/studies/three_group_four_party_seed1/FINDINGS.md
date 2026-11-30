# The three-group rule matched the one four-party containment case, and missed two overlaps

New PyPhi runs: 128 one-sided four-party rules, drawn with seed 1 by the same procedure as `four_party_ties.sample` and `three_group_four_party`. The seed-1 sample shares 0 rules with the published seed-0 sample. Hypotheses (`hypotheses.md`, commit `5c351445` on `study/three-group-four-party-seed1`) were fixed before any run of `run.py` or `score.py`. `run.py` and `score.py` were added after that commit and before the run. Wall time 145.80 s with 4 workers. 0 of 128 rules had effect-side ties. 177 in-scope states. 3 of those were overlapping. 1 of those 3 was a containment state.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 the three-group predicted feature set equals the unique minimal feature set on every overlapping state | **refuted**: 1 of 3 |
| H2 the same equality holds on every disjoint-union state | **held**: 174 of 174 |
| H3 the same equality holds on every in-scope state | **refuted**: 175 of 177 |
| H4 the same equality holds on every containment state | **held**: 1 of 1 |
| H5 at least one in-scope overlapping state appears | **held**: 3 |
| H6 if H1 is refuted, every overlapping miss is a strict superset of the true feature set | **held**: 2 of 2 misses are strict supersets |
| H7 at least one in-scope containment state appears | **held**: 1 |

The one H1 match is also the one containment state: rule 1074036352, state 31 (everyone on). The two union lists are {0, 1, 2} and {0, 1, 2, 3}. The predicted set and the true set are the same three pairs: {0,3}, {1,3}, {2,3}.

The two misses are both proper overlaps, and both have the same union lists as the published seed-0 four-party miss: {0, 1, 2} and {0, 2, 3}. In both, the true set is {0,3}, {1,3}, {2,3}, and the rule adds {0,1} and {1,2}. They are rule 1484749440, state 31 (everyone on), and rule 3493299583, state 15 (the four parties on and the mediator off).

## What it means

On a fresh four-party sample the three-group rule still matches every case where the two lists do not overlap. A containment state appeared this time, and the containment reading of the rule held on that one state. The two overlapping misses kept every true pair and added the same two extras as the seed-0 four-party miss.

## Limits

The 128 one-sided four-party rules drawn with seed 1 only, 24 party renamings with S held fixed. Other seeds and families were not tested here. H4 is one containment state, not a broad test of the containment reading.
