# Cause mixed cuts

Shows that the cause value at every cut of a threshold hub, including cuts that mix the hub with people, is one likelihood ratio written from the rules alone.

```
python org_frontier/studies/cause_mixed_cuts/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/cause_mixed_cuts/run.py --write --jobs 4   # full run (28 cells, 932 cuts)
```

**Result: all five hypotheses held.** The rule matched all 932 cuts (largest difference 4.4e-16), PyPhi's partitioned probability equalled the hand-computed one in 960/960 checks, and adding the hub to a group of people added exactly the hub-alone value (452/452). This also explains the hub-cut fit from the earlier study.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
