# Anatomy of the parity forms that do not bind

`holdout_connectivity_parity` found 27 strongly connected forms with an XOR/XNOR node (12 of 105 at n = 4,
15 of 52 at n = 5) that do not bind under any tie choice. This study asks what they have in common, using the
stored scores of that study and a battery of five structural features fixed in `hypotheses.md` before any
computation. No new Φ is computed: the script recomputes structure from the same seeds (n = 4: seed 280;
n = 5: seed 281) and joins it to the stored scores.

```
python org_frontier/studies/parity_nonbinder_anatomy/run.py          # prints the numbers, about 2 s
python org_frontier/studies/parity_nonbinder_anatomy/run.py --write  # also writes results/results.json
```

**Result: four of five predictions refuted.** No parity form, binding or not, has a node frozen across the
reachable states (0 of 27, 0 of 130), so H1 failed on the first count. Reachable-state counts, the presence of
a copy/negate node and the best single feature of the battery do not separate the failures (the best
feature scores 0.8280, exactly the always-"binds" baseline). The one supported prediction (H3): 25 of the 27
non-binders have exactly one parity node, against 83 of the 130 binders. A labelled post-hoc count follows
from that and is the subject of the next study: 49 forms have two or more parity nodes and only 2 of them
fail.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).

CI check: `parity-nonbinder-anatomy` in `ci/reproduce.json` re-derives its three headline numbers.
