# The quiet-state switch point to 0.001

Pre-registered (hypotheses `d563b2b`). OR_n groups (n = 3 … 6), reading noise x, no flip noise; four new grid points at step 0.001 inside each 0.005 interval found by `swap_switch_point`.
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/switch_point_fine/run.py --quick    # CI, ~10 s
python org_frontier/studies/switch_point_fine/run.py --write    # ~5 min on 8 cores
python org_frontier/studies/switch_point_fine/posthoc.py --write
```

**Result:** switch points 0.358 (n = 3), 0.321 (n = 4), 0.292 (n = 5), 0.268 (n = 6). H2, H4, H5, H6 supported; H1 and H3 refuted. The "gaps shrink by exactly 0.005" pattern of the previous study did not survive: the gaps are 0.037, 0.029, 0.024.
Post-hoc: 1/x rises by 0.322, 0.309, 0.307 per added voter, and a straight line in 1/x fits all four intervals (slope between 0.3145 and 0.315).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
