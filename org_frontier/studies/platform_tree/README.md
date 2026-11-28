# Platform tree

A root platform R that talks only to two middle platforms M1, M2, which talk to their own leaf parties L1,
L2 (R' = op(M1, M2); M_i' = op(R, L_i); L_i copies M_i, or keeps its own state). Rules AND/OR at each level:
8 forms, exact IIT 4.0 φ for every subset in every reachable state.

```
python org_frontier/studies/platform_tree/run.py --quick   # CI subset, ~10 s
python org_frontier/studies/platform_tree/run.py --write   # full run, ~25 s
```

**Result: all five pre-registered predictions held, but three of them were not independent tests.** The whole
five-node tree binds (Φ = 2.0, below the 4.0 of a flat four-party hub) only when the root and middle rules
match (AND/AND, OR/OR); mixed rules give 0. With the leaves not answered, nothing binds as a whole and no leaf
is in any top unit. Post hoc: the answered tree is the same graph as `multihoming_platforms` with the nodes
renamed, and all four rule pairs reproduce its numbers exactly.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
