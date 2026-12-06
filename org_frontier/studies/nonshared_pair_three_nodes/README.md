# nonshared_pair_three_nodes: the leftover-pair reading of overlapping lists holds on a fresh three-node sample

Follow-up to `two_clause_three_nodes`. A three-clause rule — unions when the lists are disjoint, the pair of unshared parties when two two-party lists share one person, and the intersection clause otherwise — was pre-registered on 1,000 new three-node networks (seed 6103).

```
python org_frontier/studies/nonshared_pair_three_nodes/run.py --write --jobs 2
python org_frontier/studies/nonshared_pair_three_nodes/score.py
python org_frontier/studies/nonshared_pair_three_nodes/posthoc.py
```

**Result: all six pre-registered predictions held.** On 416 in-scope states, the cheapest choices are the support-minimal strings (416 of 416) and the three-clause rule matches the true feature set (416 of 416). The feature graphs are only empty, one pair, or two pairs sharing a node. Class-level readings H4–H6 held (118 of 118, 181 of 181, 701 of 701). Clause use, after the fact: 384 disjoint-union, 31 exclusive-pair, 1 intersection.

Files: [hypotheses.md](hypotheses.md) (commit `aeb77b66`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [posthoc.py](posthoc.py), [BACKLOG.md](BACKLOG.md).
