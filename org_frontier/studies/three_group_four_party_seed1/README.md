# Three-group rule on a fresh sample of one-sided four-party overlaps

Follow-up to `three_group_four_party`. That study's seed-0 sample had one overlapping miss and no containment state, so the containment reading was not tested. This study pre-registered the same rule on a fresh sample of 128 one-sided four-party rules drawn with seed 1, which shares no rules with seed 0, and computed new tie tables.

```
python org_frontier/studies/three_group_four_party_seed1/run.py --write --jobs 4
python org_frontier/studies/three_group_four_party_seed1/score.py --write
```

**Result: H2, H4, H5, H6, and H7 held; H1 and H3 were refuted.** On 177 in-scope states, the three-group rule matched all 174 disjoint-union states and 1 of 3 overlapping states. The one match is the one containment state. Both misses were strict supersets.

Files: [hypotheses.md](hypotheses.md) (commit `5c351445`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
