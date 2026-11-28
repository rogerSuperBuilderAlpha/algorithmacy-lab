# Eight-node state sweep for the four-listener case

`listeners_matching_four` measured the whole φ of the four-listener triangle (a second listener on P1) in the all-ones state only. Here every reachable state is analysed
(19 per listener rule, 38 eight-node analyses). Exact IIT 4.0.

```
python org_frontier/studies/listeners_matching_sweep/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/listeners_matching_sweep/run.py --write   # full run (about 20 minutes, four processes)
```

**Result: H1 and H2 SUPPORTED.**
- With each listener rule, all-ones is the state with the largest whole φ: 4.000000 (AND-rule listeners) and 1.660150 (OR-rule).
- It is the only one of the 19 reachable states with whole φ above 0, for each rule (the other 18 are exactly 0.000000).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/run_output.txt](results/run_output.txt), [BACKLOG.md](BACKLOG.md).
