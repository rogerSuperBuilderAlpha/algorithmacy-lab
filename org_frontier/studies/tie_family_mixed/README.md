# Does the tie-family rule predict mixed listener rules?

`a_copy_listener_cuts` read the whole φ of four listener systems as "the number of cheapest-to-isolate listeners times their cost". That reading was found after the run. Here it is tested ahead of the data on five systems
with mixed AND and OR listener rules (7 nodes: 61888 partitions; 8 nodes with the A-copying listener: 510313). Exact IIT 4.0.

```
python org_frontier/studies/tie_family_mixed/run.py --quick   # CI subset: m = 2 AND-rule control (about 15 s)
python org_frontier/studies/tie_family_mixed/run.py --write   # full scan (about 25 minutes, six processes)
```

**Result: H1, H2 and H3 SUPPORTED.**
- Whole φ = 0.415037 for (AND, AND, OR), (OR, AND, AND) and (AND, AND, OR) + copy; 0.830075 for (AND, OR, OR) with and without the copy.
- The number of partitions at the minimum normalized φ is 1 (one-OR systems) and 3 (two-OR systems), 2^r − 1 in all five.
- In all five the chosen cut puts exactly the OR-rule listeners alone and nothing else, never an AND-rule listener or E4.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/](results/), [BACKLOG.md](BACKLOG.md).
