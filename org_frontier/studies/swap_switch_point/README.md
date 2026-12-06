# Where exactly does the quiet state stop being the strongest state?

Pre-registered (hypotheses `6feeb10`) pin-down to 0.005 of the switch points found only to 0.025 in `swap_state_switch`, plus a new n = 6.
OR_n voting groups, reading noise x, no flip noise. Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/swap_switch_point/run.py --quick     # CI, ~10 s
python org_frontier/studies/swap_switch_point/run.py --write     # ~40 min on a busy box (OR6: ~150 s per state per point)
python org_frontier/studies/swap_switch_point/posthoc.py --write
```

**Result:** switch points 0.360 (n = 3), 0.325 (n = 4), 0.295 (n = 5), 0.270 (n = 6). H2, H3, H4, H5, H6 supported; H1 refuted (OR4 0.325, predicted 0.305 to 0.320).
Post-hoc: the gaps between successive switch points are 0.035, 0.030, 0.025.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
