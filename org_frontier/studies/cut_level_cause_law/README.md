# Cut-level cause law

Is the spare-voter cause formula g(p)·a/D the cause value at one cut (person 1's outgoing links), whatever cut PyPhi reports? Tested on spare, all-yes and "any yes" hubs, with the cause and effect values at two fixed cuts evaluated directly.

```
python org_frontier/studies/cut_level_cause_law/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/cut_level_cause_law/run.py --write --jobs 4   # full run (40 cells)
```

**Result: the explanation holds; one sub-prediction refuted.** The cause at person 1's cut equals the formula in 40 of 40 cells, including all-yes (12/12) and "any yes" (8/8) where the reported cause is different. In all 12 all-yes cells the reported cause is higher than that value (1.60 to 3.76 times), which resolves the earlier "k = m inconsistency". Cut P is below the formula for r > ½ and above for r < ½ (16/16) and is never a zero partition (20/20). Refuted: the effect value at person 1's cut in "any yes" cells is 0, not positive (0/8).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
