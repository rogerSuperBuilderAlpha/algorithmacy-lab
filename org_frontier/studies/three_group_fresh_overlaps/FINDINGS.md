# The three-group rule matched one of ten fresh overlapping cases, and one miss was not a superset

New PyPhi runs: 128 one-sided five-party rules, drawn with seed 1 by the same procedure as `five_party_ties.sample` and `exclusive_set_one_sided`. The seed-1 sample shares 0 rules with the published seed-0 sample. Hypotheses (`hypotheses.md`, commit `d3f7009d` on `study/three-group-fresh-overlaps`) were fixed before any run of `run.py` or `score.py`. `run.py` and `score.py` were added after that commit and before the run. Wall time 1162.63 s with 4 workers. 0 of 128 rules had effect-side ties. All 128 rules had at least one in-scope state (165 in-scope states in total). 10 of those were overlapping.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 the three-group predicted feature set equals the unique minimal feature set on every overlapping state | **refuted**: 1 of 10 |
| H2 the same equality holds on every disjoint-union state | **held**: 155 of 155 |
| H3 the same equality holds on every in-scope state | **refuted**: 156 of 165 |
| H4 if H1 is refuted, every overlapping miss is a strict superset of the true feature set | **refuted**: 8 of 9 misses are strict supersets; 1 is not |
| H5 at least one in-scope overlapping state appears | **held**: 10 |

The one H1 match is rule 2254909335, state 31. The two union lists are {0, 2} and {0, 1, 2, 3, 4}. The predicted set and the true set are the same six pairs: {0,1}, {0,3}, {0,4}, {1,2}, {2,3}, {2,4}.

The one non-superset miss is rule 1753521664, state 63. The two union lists are {1, 2, 3, 4} and {0, 1, 3}. The true set is {0,1}, {0,2}, {1,2}, {1,3}, {3,4}. The three-group rule predicted eight pairs. It dropped the true pair {1,3} and added {0,3}, {0,4}, {1,4}, and {2,3}.

The other eight misses are listed in `results/score.json`. In each of those eight, the predicted set contains every true pair and adds extra pairs.

## After the fact (post hoc)

- Four of the ten overlaps are containment states (one union a nonempty proper subset of the other). The single H1 match is one of those four (rule 2254909335, state 31). The other three containment states are among the eight strict-superset misses.
- This is the first recorded case in which the three-group rule dropped a true pair. On the published seed-0 misses, and on the one four-party miss, every miss had been a strict superset.

## What it means

On a fresh sample the three-group rule still matches every case where the two lists do not overlap. It does not reliably read overlapping cases: it matched only one of ten, and the "misses only add extra pairs" pattern failed on one of the nine misses.

## Limits

The 128 one-sided five-party rules drawn with seed 1 only, 120 party renamings with S held fixed. Other seeds and families were not tested here.
