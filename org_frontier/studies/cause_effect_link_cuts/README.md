# Cause and effect link cuts

Extends the likelihood-ratio rule from cuts of whole nodes to cuts of any set of individual links (hub→person and person→hub), on both the cause and the effect side.

```
python org_frontier/studies/cause_effect_link_cuts/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/cause_effect_link_cuts/run.py --write --jobs 4   # full run (20 cells, 2796 link sets)
```

**Result: all five hypotheses held.** The rule matched all 2796 link sets on both sides (largest difference 4.0e-15), PyPhi's partitioned probability equalled the hand-computed one in 5592/5592 checks, cutting one hub→person link gave the same value for every person, including those off in the past (92/92), and values added across the two link families (2388/2388).

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
