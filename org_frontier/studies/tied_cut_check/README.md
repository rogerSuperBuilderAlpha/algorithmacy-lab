# Tied cut check

Is "person 1's outgoing links" a real cheapest cut for spare-voter hubs, or the first of many tied cuts? Every system partition is evaluated for each cell.

```
python org_frontier/studies/tied_cut_check/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/tied_cut_check/run.py --write --jobs 4   # full run (44 cells)
```

**Result: refuted in part.** Ties exist in 24/24 spare cells (3, 16, 4, 75, 25 or 5 tied partitions depending on the rule), the smallest cause over all partitions is 0 while the reported cause is above 0 (24/24), so the earlier cause formula describes one tied cut, not a minimum. Controls were not always unique (9/12), and "any yes" ties did not all have zero cause (0/8).

Files: [hypotheses.md](hypotheses.md), [run.py](run.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
