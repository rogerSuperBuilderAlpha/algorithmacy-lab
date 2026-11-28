# Closed formulas for hubs under commit noise, and when adding a person helps

Backlog item 4 of `noise_formula/BACKLOG.md` and a formula for the curves in `parity_vs_conjunctive_noise`.
Pre-registered formulas for conjunctive and parity hub φ under hub flip noise, tested on n = 2 to 7 and noise 0.005 to 0.49.

```
python org_frontier/studies/hub_noise_laws/run.py --quick   # CI subset, ~4 s
python org_frontier/studies/hub_noise_laws/run.py --write   # full run
```

**Result: all nine hypotheses supported.** Parity φ = 2^(2−n) · (1 − p)(1 + log2(1 − p)), so each added person halves it. The
conjunctive hub's cause φ is c · log2(c · 2^(n−1)) with c = (1 − p) / (1 + (2^(n−1) − 2) p); one more person raises φ only below a rate that
falls with size (0.321876 for 2→3 down to 0.006070 for 6→7).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
