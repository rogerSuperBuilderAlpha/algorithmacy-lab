# Effect group cuts

Tests, on the effect side, the likelihood-ratio rule that explained the cause side: the effect value at every cut of a threshold hub is P·log2(P / P_C).

```
python org_frontier/studies/effect_group_cuts/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/effect_group_cuts/run.py --write --jobs 4   # full run (28 cells, 804 cuts)
```

**Result: all five hypotheses held.** The rule matched all 804 cuts (largest difference 1.8e-14), no-hub cuts were exactly 0 when enough uncut people stay on (192/192) and positive otherwise (196/196), and at the hub's cut effect / cause = D in 28/28 cells.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
