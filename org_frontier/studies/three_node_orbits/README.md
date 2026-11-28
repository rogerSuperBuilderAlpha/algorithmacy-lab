# Three-node family, symmetry orbits: do verdicts depend only on structure?

All 4,096 three-node forms W' = f(S, C), S' = h(W, C), C' = g(W, S) (any two-input Boolean functions), scored
with the tie-aware classifier (binds under some / every PyPhi tie choice). The 48 symmetries "relabel the
nodes × rename each node's two values" cut the family into 112 orbits; the study checks that verdicts and
values are constant on each, that strong connectivity is necessary, and describes the 288 strongly
connected forms that still do not bind.

```
python org_frontier/studies/three_node_orbits/run.py --quick   # CI subset (8 forms), ~5 s
python org_frontier/studies/three_node_orbits/run.py --write   # full run, ~5 min on 3 cores
python org_frontier/studies/three_node_orbits/posthoc.py       # post-hoc tables from results.json, no PyPhi
```

**Result: all five hypotheses supported.** 112 orbits; 0 orbits where tie-aware verdict or Φ disagrees; no
form binds without a strongly connected reads graph (2,288 bind, 288 strongly connected forms do not); 0
tie-dependent forms; 7 distinct Φ values (0.415037 to 6.0). Post hoc: the 288 non-binders fall in 7 orbits
and none has a parity node.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
