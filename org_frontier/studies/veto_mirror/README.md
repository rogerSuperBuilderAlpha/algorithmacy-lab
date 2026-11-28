# The mirror of the five-party veto votes

Pre-registered check that a weighted vote (w, q) and its complement-quota mirror (w, W − q + 1) give identical whole Φ,
top φ and tie sets at five parties, for the six `veto_hybrids` rules at η = 0.05 and 0.2. Exact IIT 4.0 Φ (PyPhi pin
`b78d0e342`).

```
python org_frontier/studies/veto_mirror/run.py --quick   # CI, ~5 s
python org_frontier/studies/veto_mirror/run.py --write   # 12 six-node cases
```

**Result:** H1–H6 supported; whole Φ, top φ and tie sets identical in 12 of 12 cases (largest relative difference 7e-14).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
