# leftover_unit_other_family_b

Whether the listeners-off leftover unit m × log2(2^r / (2^r − 1)) also holds when the off-listeners use NAND or not-A, not only XOR.

Hypotheses were fixed in [hypotheses.md](hypotheses.md) (commit `9eb42f13`) before any NAND or not-A leftover-unit system was scored. Builds on `leftover_unit_follows_group_size`. PyPhi IIT 4.0 (pin `b78d0e342`).

H1 through H4 were supported: NAND and not-A match the XOR leftover unit at r = 2 (log2(4/3)) and at r = 5 (log2(32/31)), and the cheapest cut isolates only the platform that has a listener.

```
python org_frontier/studies/leftover_unit_other_family_b/run.py --write
python org_frontier/studies/leftover_unit_other_family_b/run.py --quick
```
