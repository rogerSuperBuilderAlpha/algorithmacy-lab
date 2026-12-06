# System phi closed form

A closed form for the system phi of an all-yes threshold hub and the noise level q* where the reported cut switches from removing all person->hub links to removing all hub->person links.

```
python org_frontier/studies/system_phi_closed_form/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/system_phi_closed_form/run.py --write --jobs 4   # full run (35 cells), under a minute
```

**Result: all seven hypotheses held.** System phi matched the formula in 32/32 all-yes cells (largest difference 1.1e-15), the reported family matched in 32/32, the switch point was right on both flanks in 16/16 checks, spare-voter cells gave exactly 0 (3/3).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
