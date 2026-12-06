# Late-stop prospective test

A prospective test of the rules from `early_stop_rule` (PR #1113) and `late_stop_classes` (PR #1126) on cells they were never fitted or tested on: two new noise settings at m = 5 and the first PyPhi runs at m = 6 (7 nodes, 61,888 cuts in PyPhi's list).

```
python org_frontier/studies/late_stop_prospective/run.py --quick   # CI subset (4 cells)
python org_frontier/studies/late_stop_prospective/run.py --write --jobs 6   # full run (1,406 cells + 4 control), about 3 minutes
```

**Result: all four hypotheses held and the pre-registered control passed.** In 1,406 run cells (640 at m = 5, 766 at m = 6) PyPhi never stopped in exactly the 4 tight-uniform cells that were run (H1, 1,406/1,406), the stop position equalled the frozen closed-form position in 1,406/1,406 cells (H3), the 26 cells that stopped after position 8 were all in the late class (H2, 26/26) and were exactly the 26 predicted cells at the predicted positions (H4, 26/26), including the m = 6 positions 173, 1,063 (twice) and 1,212. At p = 0.5 the four tight-uniform control cells stopped at position 1 in 4/4 (C1). Two m = 6 tight-uniform cells were not run (each would read 61,888 cuts); they are outside every score.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
