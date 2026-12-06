# The quorum ratio law at six voters

Pre-registered test of `quorum_ratio_law` (largest subset φ = R × whole Φ, R = voter groups too small to settle the
vote alone) on the first seven-node cases: 2-of-6 (R = 7), 3-of-6 and 4-of-6 (R = 22), under independent input noise
η = 0.2 (and 0.05 for 3-of-6). Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`.

```
python org_frontier/studies/six_voter_law/run.py --quick   # CI: prints R for the three rules (no PyPhi), ~5 s
python org_frontier/studies/six_voter_law/run.py --write   # full run, ~20 min wall on 8 cores with other load
```

**Result:** all four hypotheses supported. Ratios 7.0000 (2-of-6), 22.0000 (3-of-6 at both η), 22.0000 (4-of-6), with
4-of-6 giving the same whole Φ and top φ as 3-of-6; the full group is never among the strongest subsets.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
