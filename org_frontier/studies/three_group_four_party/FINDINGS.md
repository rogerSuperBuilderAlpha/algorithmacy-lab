# The three-group rule missed the one four-party overlap and added two extra pairs

New PyPhi runs: 128 one-sided four-party rules, drawn with seed 0 by the same procedure as `four_party_ties.sample`. Hypotheses (`hypotheses.md`, commit `e557ee55` on `study/three-group-four-party`) were fixed before any run of `run.py` or `score.py`. `run.py` and `score.py` were added after that commit and before the run. Wall time 275.62 s with 2 workers. 0 of 128 rules had effect-side ties. All 128 rules had at least one in-scope state (183 in-scope states in total).

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 the three-group predicted feature set equals the unique minimal feature set on every overlapping state | **refuted**: 0 of 1 |
| H2 the same equality holds on every disjoint-union state | **held**: 182 of 182 |
| H3 the same equality holds on every in-scope state | **refuted**: 182 of 183 |
| H4 the same equality holds on every containment state | **held vacuously**: 0 containment states |
| H5 at least one in-scope overlapping state appears | **held**: 1 |
| H6 if H1 is refuted, every overlapping miss is a strict superset of the true feature set | **held**: the one miss is a strict superset |

The one overlapping state is rule 1113356928, state 31 (all four parties and the mediator on). The two union lists are {0, 1, 2} and {0, 2, 3}. The three-group rule predicted five pairs: {0,1}, {0,3}, {1,2}, {1,3}, {2,3}. The true set is the three pairs {0,3}, {1,3}, {2,3}. The prediction kept all three true pairs and added {0,1} and {1,2}.

## After the fact (post hoc)

- No in-scope state had one union sitting inside the other, so the containment reading was not tested on this family.
- The true feature set of the one overlap is the three pairs that join party 3 to each of parties 0, 1, and 2. The two extra pairs the three-group rule added are the pairs among {0, 1, 2} that the rule draws because 1 is only on the first list and {0, 2} are on both.

## What it means

On this four-party family the three-group rule still matches every case where the two lists do not overlap. It had one overlapping case to test, and it missed that case in the same way as the four five-party misses: it kept every true pair and added extra pairs. The containment reading had no cases.

## Limits

The 128 one-sided four-party rules of `four_party_ties` (seed 0) only, 24 party renamings with S held fixed. Other four-party families were not tested.
