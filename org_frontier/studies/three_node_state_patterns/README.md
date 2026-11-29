# three_node_state_patterns: the verdict over renamings is an OR of simple per-state patterns

`odd_counts_three_nodes` left one network (582) that binds under 5 of the 6 renamings and fits neither the "order of two nodes" nor the "single-node position" pattern. Reading tested here: the
verdict is the OR over states with tied cause choices of a per-state pattern, and each per-state pattern is itself constant, a pair order, or a single-node position class (or its complement).

```
python org_frontier/studies/three_node_state_patterns/run.py --write     # 58 + 1,000 tie tables (~85 s with 2 workers)
python org_frontier/studies/three_node_state_patterns/score.py --write
python org_frontier/studies/three_node_state_patterns/posthoc.py
```

**Result: all six pre-registered predictions held.** Over 110 numbering-sensitive networks (58 from the earlier study, 52 among 1,000 new ones), all 116 non-constant per-state patterns are pair or position classes (116 of 116).
Network 582 has two non-constant states: "node 1 numbered before node 0" (3 of 6) and "node 2 not at the top position" (4 of 6); their union is 5 of 6. Both networks whose global pattern is "other" (582 and the new network 540) have two
non-constant states, and all 104 networks with one non-constant state fit a pair or position pattern globally.

Files: [hypotheses.md](hypotheses.md) (commit `22becf17`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [posthoc.py](posthoc.py), [BACKLOG.md](BACKLOG.md).
