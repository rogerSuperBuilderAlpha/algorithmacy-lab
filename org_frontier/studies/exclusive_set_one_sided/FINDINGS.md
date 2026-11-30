# The leftover-set clause had cases on one-sided five-party rules, and it missed them

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9; one tie table per rule. Hypotheses (`hypotheses.md`,
commit `ad9221ab` on `study/exclusive-set-one-sided`, with `run.py` and `score.py`) were fixed before any run
of this script. `run.py` was not edited afterwards. The 128 one-sided rules are those drawn with seed 0 by the
same procedure as `five_party_ties.sample`. I had not computed any one-sided five-party tie table, union list,
leftover set, or clause before the hypotheses commit.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 possible winners equal the support-minimal strings of T_rel, every in-scope state | **held**: 171 of 171 |
| H2 the three-clause predicted feature set equals the unique minimal feature set | **refuted**: 163 of 171 |
| H3 every in-scope feature set is empty or a complete bipartite graph K(A, B) | **refuted**: 165 of 171 |
| H4 the intersection clause is used iff the state is an all-five overlap | **refuted**: 170 of 171 |
| H5 every overlapping state is an exclusive-set overlap or an all-five overlap | **refuted**: 7 of 8 |
| H6 at least one in-scope state is an exclusive-set overlap | **held**: 6 exclusive-set overlaps |
| H7 at least one in-scope state has a mixed verdict | **held**: 38 mixed verdicts |

Analysis plus PyPhi wall time 1784.07 s (3 workers). 0 of 128 rules had effect-side ties. All 128 rules had at least one in-scope state (171 in-scope states in total). Binding verdicts under the 120 party renamings: 71 always binding, 62 never binding, 38 mixed. Clause use: 163 disjoint-union, 6 exclusive-set, 2 intersection.

The eight H2 misses are the eight overlapping states. On the 163 disjoint-union states, H1–H4 all hold.

The six H3 misses are six of those eight overlaps, whose unique minimal feature sets have 3, 5, 5, 5, 8, and 8 edges and are not complete bipartite graphs. The other two overlaps have complete bipartite feature sets (one with 6 edges, K_{2,3}; one with 4 edges, a 4-cycle) that still do not match the three-clause prediction.

The H4 and H5 miss is the same state: rule 2505670391, state 31. One union list is {0, 1, 3, 4} and the other is {0, 4}. The lists overlap, one leftover set is empty, and neither list is all five, so the intersection clause was used and the predicted feature set was empty. The true feature set is the 4-cycle {0,1}, {0,3}, {1,4}, {3,4}.

## After the fact (post hoc)

- The three-clause rule matched 163 of 163 states whose union lists are disjoint, including 6 states whose feature set is the complete bipartite graph K_{2,3} (six edges). That graph type could not appear in the earlier three-node studies and did not appear in `exclusive_set_five_party`.
- It missed 8 of 8 overlapping states. The exclusive-set clause was used in 6 of those 8 and matched none of them. The intersection clause was used in the other 2 and matched neither.
- Feature-graph edge counts: 133 empty, and among the states that match, 1 with one edge, 1 with two, 1 with three, 21 with four, and 6 with six. The eight misses account for the remaining counts (one 3-edge non-bipartite set, three 5-edge sets, one unmatched 4-cycle, one unmatched K_{2,3}, and two 8-edge sets).

## What it means

On this non-symmetric family the leftover-set clause finally had cases, and the written three-clause rule did not read the true comparisons in any of those overlapping cases. When the two lists do not overlap, the first clause still matches, including the new K_{2,3} diagrams. The overlapping cases, and the one containment overlap that is not an all-five overlap, need a new reading.

## Limits

The 128 one-sided five-party rules of `five_party_ties` (seed 0) only, 120 party renamings with S held fixed. Other non-symmetric families were not tested.
