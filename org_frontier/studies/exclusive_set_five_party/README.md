# exclusive_set_five_party: the leftover-set clause had no overlapping cases to test

Follow-up to `when_intersection_fires` backlog items 1 and 2. The exclusive-set generalization of the leftover-pair clause, the three-clause rule, and the "one list names everyone" predictor were pre-registered on all 62 non-constant five-party count profiles.

```
python org_frontier/studies/exclusive_set_five_party/run.py --write --jobs 4
python org_frontier/studies/exclusive_set_five_party/score.py
```

**Result: H1–H4 held; H5 held vacuously.** On 104 in-scope states the cheapest choices are the support-minimal strings, the three-clause rule matches the true feature set, and every feature set is empty (104 of 104). The intersection clause is used if and only if the state is an all-five overlap (104 of 104). There were no overlapping states, so the exclusive-set clause was never used. A first print of H4 as 90 of 104 was a scorer typo (`is_all_five` could return a set); under the written definition H4 is 104 of 104. The typo is disclosed in [FINDINGS.md](FINDINGS.md). Wall time 2413.47 s with 4 workers. 0 effect-side ties.

Files: [hypotheses.md](hypotheses.md) (commit `0302dd74`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
