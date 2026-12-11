# A single three-group clause for overlapping union lists

Follow-up to `exclusive_set_one_sided`. That study found the leftover-set clause missed all 8 overlapping states. This study writes a single complete three-group clause and scores it on those already-published states. There are no new PyPhi runs.

```
python org_frontier/studies/revised_exclusive_set/score.py --write
```

**Result: H2 and H4 held; H1 and H3 were refuted.** The three-group clause matched 4 of 8 overlapping states, including the containment 4-cycle the old rule missed, and matched all 163 disjoint-union states (167 of 171 in all). On the four misses it added extra pairs that are not in the true set.

Files: [hypotheses.md](hypotheses.md) (commit `5724e0d4`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
