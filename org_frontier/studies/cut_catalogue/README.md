# Every cut of the complete platform triangle

`cut_shapes` reported that the cheapest cut of the complete AND/AND triangle splits all k + 1 nodes apart, with φ = k(k + 1).
This study scores **every** partition PyPhi enumerates (150, 1061 and 7896 at k = 3, 4, 5; all-ones state; exact IIT 4.0) on its
own, instead of only the winner.

```
python org_frontier/studies/cut_catalogue/run.py --quick   # CI subset: the k = 3 all-singletons control
python org_frontier/studies/cut_catalogue/run.py --write   # full run (about 5 minutes)
```

**Result: all five pre-registered predictions are REFUTED as written, because they assumed the winning cut is the one with the
lowest raw φ. It is not.** PyPhi minimises the *normalized* φ (φ divided by the number of node pairs cut), and in this system
every one of the 150 / 1061 / 7896 partitions has normalized φ exactly 1.0. Ties are broken by the **largest** raw φ. So
k(k + 1) is the raw φ of the partition that cuts the most node pairs, not the cheapest cut. The lowest raw φ at k = 3, 4, 5 is
3.0, 4.0, 5.0.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
