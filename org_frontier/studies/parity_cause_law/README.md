# Parity cause law

Prospective test of a cause-side law for the parity hub with commit noise p and people noise q: cause φ = min(Cut P, Cut H) / D.

```
python org_frontier/studies/parity_cause_law/run.py --quick   # CI subset (2 cells)
python org_frontier/studies/parity_cause_law/run.py --write --jobs 4   # full run (60 cells)
```

**Result: six of six hypotheses supported.** Cause φ matches the formula in 60 of 60 new cells, including the 20 above the people-noise crossing where the earlier formula failed; effect φ 60/60; system φ equals cause φ 60/60; cause is strictly below effect 60/60; the cause state is the hub on plus an odd number of people on, 60/60.

Files: [hypotheses.md](hypotheses.md), [laws.py](laws.py), [predictions.json](predictions.json), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
