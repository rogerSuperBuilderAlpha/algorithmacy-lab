# Read the cut values of each listener isolation

`listener_cost_derivation` explained a listener's price as the cheaper of cutting its outputs (cost 1) or its inputs (cost −log2 of the chance it stays at 1 with fair-coin inputs), but checked only whole φ and the
chosen cut. Here the individual cut values are read: for each listener, the partition that cuts only its outputs, only its inputs, or both. Two systems with 7 and 8 nodes, seven listeners in all
(AND, OR, XNOR, a three-input OR, AND, AND and the A-copy). Exact IIT 4.0.

```
python org_frontier/studies/listener_cut_values/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/listener_cut_values/run.py --write   # full run (about 2 minutes)
```

**Result: H1 to H4 all SUPPORTED.**
- Outputs-only isolation: raw, cause and effect values are exactly 1.0 for all seven listeners.
- Inputs-only isolation: AND 2.0, OR 0.415037, XNOR 1.0, three-input OR 0.192645, copy 1.0.
- Both directions: exactly the sum of the other two.
- Exactly one isolation partition of each kind per listener.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/](results/), [BACKLOG.md](BACKLOG.md).
