# The exclusive-set clause had no overlapping states to test on five-party count profiles

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), threshold 1e-9; one tie table per profile. Hypotheses (`hypotheses.md`,
commit `0302dd74` on `study/exclusive-set-five-party`, with `run.py` and `score.py`) were fixed before the run.
After the run, `is_all_five` in `run.py` was changed to return a real true/false value. The original `and`/`or`
expression could return a set; `False == set()` is false, so the first scorer printed H4 as 90 of 104. Under the
written definition in `hypotheses.md` (the other list is a nonempty proper subset of the five parties), those 14
cases are not all-five overlaps, the intersection clause was not used, and H4 holds in 104 of 104. The scored
run uses the corrected function. No PyPhi table was recomputed. I had not computed any five-party tie table,
union list, or clause before the hypotheses commit.

## Results (`results/score.json`)

| Prediction | Result |
|---|---|
| H1 possible winners equal the support-minimal strings of T_rel, every in-scope state | **held**: 104 of 104 |
| H2 the three-clause predicted feature set equals the unique minimal feature set | **held**: 104 of 104 |
| H3 every in-scope feature set is empty or a complete bipartite graph K(A, B) | **held**: 104 of 104 |
| H4 the intersection clause is used iff the state is an all-five overlap | **held**: 104 of 104 (first print 90 of 104 was a scorer typo, disclosed above) |
| H5 every overlapping state is an exclusive-set overlap or an all-five overlap | **held vacuously**: 0 overlapping states, so the exclusive-set clause was never used |

Analysis plus PyPhi wall time 2413.47 s (4 workers). 0 of 62 profiles had effect-side ties. 44 profiles had at least one in-scope state; 18 had none. Across the 104 in-scope states, the binding verdict was constant under all 120 party renamings: 78 always binding, 26 never binding, 0 mixed. The unique minimal feature set was empty in all 104. Clause use: 104 disjoint-union, 0 exclusive-set, 0 intersection. Union-list shapes: both lists empty in 58, the binding list all five and the non-binding list empty in 32, the reverse in 14.

## After the fact (post hoc)

Five-party count profiles treat the five parties as interchangeable: each copies S, and S responds only to how many parties are on. Under that symmetry, renaming the parties cannot change whether the default tied choice binds, so the pairwise-order feature set is empty and the two union lists are never both nonempty. The leftover-set generalization and the all-five intersection predictor therefore had no overlapping cases to test. That limitation was not stated as a prediction.

## What it means

The three-clause rule matched every in-scope state in this family, but only because every feature set was empty and only the disjoint-union clause (pairing across lists that were never both nonempty) was used. The exclusive-set clause still needs a test on a family where the parties are not interchangeable, such as the one-sided five-party rules of `five_party_ties`.

## Limits

Deterministic five-party count profiles only, 120 party renamings with S held fixed. One-sided and other non-symmetric rules were not tested.
