# Exploratory census of the 19 published overlap cases

Follow-up to `revised_exclusive_set`, `three_group_fresh_overlaps`, and `three_group_four_party`. This study does not propose a new rule and does not run new PyPhi. It lays out the 19 already-published overlapping cases in one table and reports pre-registered descriptive tallies.

```
python org_frontier/studies/nineteen_overlap_census/score.py --write
```

**Result: C1 and C5 held.** Of the 19 cases, 6 are containment and 13 are proper overlap. Of the 5 three-group matches, 2 are containment and 3 are proper overlap. Of the 13 strict-superset misses, 4 are containment and 9 are proper overlap. The 5 matches do not share one leftover-size shape, and neither do the 13 strict-superset misses. Intersection size is 1 in 5 cases and 2 in 14. The mediator is on in 11 of 19 cases, including only 1 of the 5 matches.

Files: [hypotheses.md](hypotheses.md) (commit `c59888df`), [FINDINGS.md](FINDINGS.md), [results/census.json](results/census.json), [BACKLOG.md](BACKLOG.md).
