# Which listener rules can the triangle host, and what do they cost?

An XOR listener cannot even be built in the all-ones state (PyPhi: "the state cannot be reached"). That peek (disclosed in hypotheses.md) became a rule: with the AND/AND triangle and listeners Ei' = f(Pi, A),
the all-ones state is reachable exactly when f(1,1) = 1. This study tests the rule on all 16 two-input truth tables and then scores the seven reachable non-constant ones with three identical listeners each
(61,888 partitions each), comparing whole φ with 3 × min(1, −log2(m/4)), m = number of ones in the truth table. Exact IIT 4.0.

```
python org_frontier/studies/listener_rule_sweep/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/listener_rule_sweep/run.py --write   # full run (about 5 minutes)
```

**Result: H1 to H3 all SUPPORTED.**
- Reachable for exactly the 8 truth tables with f(1,1) = 1; the other 8 raise the unreachable-state error.
- Whole φ: AND, XNOR, copy of Pi, copy of A 3.0; OR, Pi-or-not-A, A-or-not-Pi 1.245112.
- Every chosen cut isolates E1, E2, E3 and nothing else.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/](results/), [BACKLOG.md](BACKLOG.md).
