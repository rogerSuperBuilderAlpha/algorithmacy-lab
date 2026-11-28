# Early-stop rule

A closed form for where PyPhi's walk over cuts stops (open item 3 of `system_phi_any_state`), read out of PyPhi on 640 fresh cells.

```
python org_frontier/studies/early_stop_rule/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/early_stop_rule/run.py --write --jobs 3   # full run (640 cells), a few minutes
```

**Result: all four hypotheses held.** The stop position PyPhi shows (counted by handing `sia` a generator of cuts and counting how many it pulls) equals the closed form's in 640/640 cells; PyPhi never stopped at position 1 (640/640); PyPhi reported a positive phi in exactly the 20 cells where the closed form says the walk never stops (640/640); and it stopped within the first nine cuts in 606/640 (94.7%, bar 90%). Over all cells PyPhi pulled 9,162 of 1,312,512 cuts (0.70%).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [gen_predictions.py](gen_predictions.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
