# Which cut makes the parity hub's repair?

Backlog item 1 of `hub_placements/BACKLOG.md`: why is a parity hub's people-noise effect φ equal to min(a, F(m, q))?

```
python org_frontier/studies/which_cut_wins/run.py --quick   # CI subset, ~5 s
python org_frontier/studies/which_cut_wins/run.py --write   # full run, ~5 min
```

**Result: six of six hypotheses supported.** The minimum cut is Cut P (people's outgoing links cut) below q* = 1 − 2^(1/m − 1) and Cut H (hub's outgoing links cut) above it,
in 16 of 16 cells. Valued separately they are worth (1 − q)^m and F(m, q) in all 32 values, so the repair is the smaller of two cuts. New n = 7 cells matched (6/6).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
