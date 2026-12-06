# Exclusive-set clause on one-sided five-party rules

Follow-up to `exclusive_set_five_party`. That study found the leftover-set clause of the three-clause pair-set rule had no overlapping cases to test, because five-party count profiles treat the parties as interchangeable. This study pre-registered the same clause, the three-clause rule, and the "one list names everyone" predictor on the 128 one-sided five-party rules of `five_party_ties`, where the parties are not interchangeable.

```
python org_frontier/studies/exclusive_set_one_sided/run.py --write --jobs 3
python org_frontier/studies/exclusive_set_one_sided/score.py
```

**Result: H1, H6, and H7 held; H2–H5 were refuted.** On 171 in-scope states, the cheapest choices are the support-minimal strings (171 of 171). Exclusive-set overlaps appeared (6) and mixed verdicts appeared (38). The three-clause rule matched the true feature set in 163 of 171: all 163 disjoint-union states, and none of the 8 overlapping states. Six of those eight feature sets are not complete bipartite graphs. The intersection clause was used once when neither list named all five parties.

Files: [hypotheses.md](hypotheses.md) (commit `ad9221ab`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
