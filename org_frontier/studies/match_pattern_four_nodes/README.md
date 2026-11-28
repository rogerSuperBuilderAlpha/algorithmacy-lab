# Do the three-node match-pattern statements carry to four AND-type nodes?

`three_node_orbits` found, post hoc, that the 512 three-node forms built only from AND-type nodes sort into 64
"match patterns" (does each node's special output match what its reader waits for?), of which 46 bind. Read
from that table, I stated two things about four-node forms: forms with a node whose output matches none of its
readers always bind (H1), and forms where every node's output matches some reader bind rarely (H2). This study
tests both on 800 random four-node all-AND forms (seed 300), 666 of them strongly connected, scored with the
tie-aware classifier (`org_frontier/tie_aware`, binds under some tie choice).

```
python org_frontier/studies/match_pattern_four_nodes/run.py --quick   # CI subset (first 40 draws), ~1 s
python org_frontier/studies/match_pattern_four_nodes/run.py --write   # full run, several minutes on 4 cores
python org_frontier/studies/match_pattern_four_nodes/posthoc.py       # post-hoc tabulation from results.json
```

**Result: H1 and H3 refuted; H2, H4, H5 supported.** The "no matching out-edge always binds" statement fails:
310 of 505 such forms bind. The balancing statement holds: 35 of 161 forms where every node has an out-match
bind (0.2174, n = 3 value 0.33). Overall 345 of 666 strongly connected forms bind (0.5180, below the predicted
0.55 to 0.85). Renaming a node's two values left verdict and Φ unchanged in 30 of 30 controls.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).

CI check: `match-pattern-four-nodes` in `ci/reproduce.json` re-derives the structure counts of the quick subset.
