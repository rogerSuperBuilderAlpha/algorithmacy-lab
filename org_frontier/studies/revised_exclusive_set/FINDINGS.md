# The three-group clause recovered the containment overlap and three others, and missed four by adding extra pairs

No new PyPhi runs: the published union lists and unique minimal feature sets of `exclusive_set_one_sided` (171 in-scope states, 8 of them overlapping) are the data. Hypotheses (`hypotheses.md`, commit `5724e0d4` on `study/revised-exclusive-set`, with a short README) were fixed before any run of `score.py` or `run.py`. I had already opened the 8 published overlap records when writing the clause; H1 is a pre-registered score of a clause written against that material, not a blind test. I had not computed the three-group diagram, or compared it with the actual feature sets, before that commit.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 the three-group predicted feature set equals the published unique minimal feature set on each of the 8 overlaps | **refuted**: 4 of 8 |
| H2 the same equality holds on each of the 163 disjoint-union states | **held**: 163 of 163 |
| H3 the same equality holds on all 171 in-scope states | **refuted**: 167 of 171 |
| H4 every in-scope state is scored by the single three-group rule (no separate intersection clause) | **held** |

The four H1 matches are rule 1793699015 state 31, rule 1822791274 state 63, rule 2046290323 state 31, and rule 2505670391 state 31 (the containment 4-cycle that the old intersection clause missed). The four misses are rule 1791337568 state 63, rule 2091239837 state 31, rule 2420385866 state 63, and rule 2468945839 state 31.

## After the fact (post hoc)

- On all four misses, the three-group diagram is a strict superset of the true feature set: it never dropped a true pair, and it added extra pairs (two, one, two, and two extra pairs respectively).
- One of the four matches is the published containment case (one union of size 4, the other a subset of size 2). The three-group rule reduces to pairing the leftover of the larger list with the smaller list, and that 4-cycle matches.
- The 163 disjoint-union matches are the expected reduction of the new clause to the old pairing rule when the lists do not overlap.

## What it means

A single three-group rule, written after seeing the 8 published overlaps, recovers the containment case the old rule missed, and three other overlapping cases, and still matches every non-overlapping case. It is not the right reading of all eight: in the four misses it adds pairs that are not in the true set. The overlapping cases still need more than this clause.

## Limits

The 171 published in-scope states of the 128 one-sided five-party rules of `exclusive_set_one_sided` only. No new tables were computed.
