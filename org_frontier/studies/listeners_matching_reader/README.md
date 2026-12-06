# Does a reader remove the zero of the A-placed fourth listener?

`listeners_matching_four` put a fourth listener on the shared party A, read by nobody, and got whole φ = 0. Here P1 or A reads it. Exact IIT 4.0, all-ones state only.

```
python org_frontier/studies/listeners_matching_reader/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/listeners_matching_reader/run.py --write   # full run (about 20 minutes, four processes)
```

**Result: H1 and H2 SUPPORTED; H3 and H4 REFUTED.**
- With a reader the whole φ is no longer 0 in any of the four systems: 4.000000 with AND-rule E1..E3 and 1.245112 with OR-rule E1..E3, whichever of P1 or A reads the fourth listener.
- So the "nobody reads it" explanation is supported by this intervention (in the all-ones state), but the OR-rule value is 1.245112, not the predicted 2.245112.
- Post hoc: 1.245112 is exactly 3·log2(4/3), the three-listener OR value, and 4.0 is the three-listener AND value plus 1.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
