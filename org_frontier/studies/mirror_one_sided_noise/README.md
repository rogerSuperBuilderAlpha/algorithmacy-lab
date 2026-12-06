# The mirror of a vote under one-sided noise

Pre-registered test (hypotheses committed first, `d3bee03c`) of whether a vote and its mirror (complement quota) behave alike under
abstention, and of the exact map "rule under abstention = mirror under forced-yes". Four-party rules (five nodes), η = 0.2,
exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/mirror_one_sided_noise/run.py --quick   # CI, ~15 s
python org_frontier/studies/mirror_one_sided_noise/run.py --write   # full run, ~10 min on a busy box
```

**Result:** H1 (36 of 36), H3, H4 (33 of 33), H5, H6 supported; H2 refuted (9 of 15, needed 10).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
