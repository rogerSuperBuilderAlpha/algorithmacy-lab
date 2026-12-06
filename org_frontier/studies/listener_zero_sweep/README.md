# XOR and the other rules the all-on state cannot host

`listener_rule_sweep` could not build an XOR listener (or any other rule with f(1,1) = 0) in the all-ones state. This study scores those eight rules in the listeners-off state (1, 1, 1, 1, 0, 0, 0), which the wiring says they can reach, and tests whether the earlier price rule still gives the whole φ. Exact IIT 4.0. Hypotheses were committed (301ecfb7) before any of these systems was built or scored.

```
python org_frontier/studies/listener_zero_sweep/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/listener_zero_sweep/run.py --write   # full run (about 7 minutes)
```

**Result: H1 SUPPORTED. H2 and H3 REFUTED.** The listeners-off state is reachable exactly when f(1,1) = 0. The price rule and the "cut off the listeners" guess both fail: the cheapest cuts isolate the platforms or the shared party, and whole φ is 0 or 0.279328 (3 × log2(16/15)), not 3 × price. See [FINDINGS.md](FINDINGS.md).
