# Why the cut opens an off-path

`why_cut_on_lists_hold` backlog item 1. The incoming-only cut leaves after-the-cut cause mass 1.0 on previous on-states at "and" 01111 and 11111, but never in the "or" setup. This study tests that the parties' next-state rule, which the cut does not change, is what blocks an off-path at those two "and" states and allows one in "or".

```
python org_frontier/studies/why_cut_opens_off_path/run.py --quick   # CI: control cell only, ~5 s
python org_frontier/studies/why_cut_opens_off_path/run.py --write   # full run, ~8 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell only ((2,1) "and" e = 0.0, state 00001 whole-group φ, MIP, incoming φ = 0, and the published off-score at 00000). It does not score H1–H4.

**Result: all four predictions held.** In "and" e = 0.0 the parties turn off from every off-state, so 01111 and 11111 still cannot come from an off-state after the cut. In "or" every on-state has a positive after-the-cut chance of coming from at least one off-state.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
