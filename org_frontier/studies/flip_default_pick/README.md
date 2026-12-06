# flip_default_pick: does reversing the tie order explain why a count profile and its flip get different default verdicts?

In `five_count_profiles` a five-party count-only rule and its flip (every node's 0 and 1 swapped, which is the same network relabelled) had the same
best-tie Φ in 62 of 62 cases but the same default Φ in only 46 of 62. Reading tested here: the swap reverses the order of state numbers, and PyPhi's
default takes the lowest-numbered tied cause state, so the default of the flip is what you get from the original's tie table by taking the HIGHEST-numbered
tied state instead.

```
python org_frontier/studies/flip_default_pick/run.py --quick          # profile counts only
python org_frontier/studies/flip_default_pick/run.py --write          # 24 tie tables (~22 min on a busy 4-core run)
python org_frontier/studies/flip_default_pick/score.py --write
```

**Result: five of six pre-registered predictions supported.** For all 16 profiles whose default Φ differs from their flip's, the highest-pick Φ of the profile's
own table equals the stored default Φ of its flip (16 of 16), and for 8 control profiles too (8 of 8). The lowest-pick Φ reproduces each profile's own stored default (24 of 24).
Lowest and highest picks differ for 16 of 16 differing profiles and 0 of 8 controls. H6 (under 20 minutes) was refuted: 1,320 s (22.0 min).

Files: [hypotheses.md](hypotheses.md) (commit `31d18e4f`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
