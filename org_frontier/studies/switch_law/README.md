# What decides when the coordinator's weakest seam changes? A formula for the switch rate

Item 2 of `noise_formula/BACKLOG.md`. Pre-registered formula for the noise rate at which the coordinator-side minimum partition of an
"any yes" group changes from the complete cut to the two-part cut, tested on n = 2 to 7.

```
python org_frontier/studies/switch_law/run.py --quick   # CI subset, ~7 s
python org_frontier/studies/switch_law/run.py --write   # scan
```

**Result: all nine hypotheses supported.** The switch is a change in PyPhi's specified effect state, from all-off to "coordinator on", at the rate where
a · log2(a · 2^(n+1)) = (1 − a) · log2(2(1 − a)/(1 − 2^(−n))), a = (1 − r)^n. Predicted rates 0.267997 (n = 6) and 0.248445 (n = 7) were confirmed by new cells either side.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/results_big.json](results/results_big.json),
[BACKLOG.md](BACKLOG.md).
