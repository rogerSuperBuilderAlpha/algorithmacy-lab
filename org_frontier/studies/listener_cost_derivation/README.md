# Where the per-listener costs come from, and the no-OR branch

`tie_family_mixed` supported "whole φ = (number of cheapest-to-isolate listeners) × (their cost)", with costs read off tables (AND listener 1, OR listener log2(4/3), copy 1). Here the costs are derived
(an isolation costs the cheaper of cutting the listener's outputs, always 1, or its inputs, −log2 of the chance it stays at 1 when its inputs are fair coins) and tested ahead of the data on four new systems,
including a listener rule that has not been used (XNOR) and a three-input OR. Exact IIT 4.0.

```
python org_frontier/studies/listener_cost_derivation/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/listener_cost_derivation/run.py --write   # full scan (about 12 minutes, six processes)
```

**Result: H1, H2 and H3 SUPPORTED.**
- No-OR branch: whole φ = 3.0 for (AND, AND, XNOR) and (XNOR, XNOR, XNOR), and 4.0 for (AND, XNOR, XNOR) + copy.
- New cost from the derivation: a three-input OR listener gives exactly log2(8/7) = 0.192645.
- In all four systems the chosen cut isolates exactly the predicted listeners and nothing else.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/](results/), [BACKLOG.md](BACKLOG.md).
