# The cause side of the "all yes" hub with two kinds of noise

Backlog item 1 of `two_noises_conjunctive/BACKLOG.md`: predict cause φ (and so system φ) for the conjunctive hub with both noises.

```
python org_frontier/studies/conjunctive_cause_law/run.py --quick   # CI subset, ~2 s
python org_frontier/studies/conjunctive_cause_law/run.py --write   # full run, ~1 min
```

**Result: six of six hypotheses supported on 54 new cells.** Cause φ = min(V_P/D, V_H/D) with D = 2^m · h0 · (a + q^m); the cause side switches cuts at the same noise level as the effect side; system φ is below effect φ exactly where D > 1. The formula is a fit that was tested prospectively.

Files: [hypotheses.md](hypotheses.md), [predictions.json](predictions.json), [laws.py](laws.py), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
