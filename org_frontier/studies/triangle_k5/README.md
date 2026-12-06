# Triangle k = 5: does whole Φ = k(k + 1) hold ahead of time?

`platform_triangle` noticed after the fact that the complete wiring (every platform reads the shared party and
every other platform) scores 6.0, 12.0, 20.0 at k = 2, 3, 4, which is k(k + 1). This study predicted k = 5 before
computing it (n = 6 nodes, exact IIT 4.0, ten systems).

```
python org_frontier/studies/triangle_k5/run.py --quick   # CI subset: the k = 5 complete AND/AND system
python org_frontier/studies/triangle_k5/run.py --write   # full run (about 15 minutes on a busy machine)
```

**Result: k(k + 1) predicted 30.0 and got exactly 30.0 (H1, H2 SUPPORTED); five of six predictions supported.**
The ring prediction failed: H4 expected 5.0 and the ring at k = 5 scores 6.0 (it was 5.0 at k = 3 and 4).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
