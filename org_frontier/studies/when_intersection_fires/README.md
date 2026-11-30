# when_intersection_fires: the intersection clause fires exactly when one list names everyone

Follow-up to `nonshared_pair_three_nodes`. The predictor that the intersection clause is used if and only if one union list is all three parties was pre-registered on 1,000 new three-node networks (seed 6104), together with the three-clause rule itself.

```
python org_frontier/studies/when_intersection_fires/run.py --write --jobs 2
python org_frontier/studies/when_intersection_fires/score.py
python org_frontier/studies/when_intersection_fires/posthoc.py
```

**Result: all five pre-registered predictions held.** On 423 in-scope states, the cheapest choices are the support-minimal strings, the three-clause rule matches the true feature set, and the feature graphs are only empty, one pair, or two pairs sharing a node (423 of 423). The intersection clause is used if and only if one union list names all three parties (423 of 423). All 33 overlapping states are either that shape or the leftover-pair shape. Clause use, after the fact: 390 disjoint-union, 31 exclusive-pair, 2 intersection.

Files: [hypotheses.md](hypotheses.md) (commit `86f57ca6`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [posthoc.py](posthoc.py), [BACKLOG.md](BACKLOG.md).
