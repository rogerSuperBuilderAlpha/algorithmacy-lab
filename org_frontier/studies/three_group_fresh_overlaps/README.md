# Three-group rule on a fresh sample of one-sided five-party overlaps

Follow-up to `revised_exclusive_set`. That study wrote the three-group rule after seeing the eight published overlaps from the seed-0 sample. This study pre-registered the same rule on a fresh sample of 128 one-sided five-party rules drawn with seed 1, which shares no rules with seed 0, and computed new tie tables.

```
python org_frontier/studies/three_group_fresh_overlaps/run.py --write --jobs 4
python org_frontier/studies/three_group_fresh_overlaps/score.py --write
```

**Result: H2 and H5 held; H1, H3, and H4 were refuted.** On 165 in-scope states, the three-group rule matched all 155 disjoint-union states and 1 of 10 overlapping states. Eight of the nine misses were strict supersets; one miss dropped a true pair and added extras.

Files: [hypotheses.md](hypotheses.md) (commit `d3f7009d`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
