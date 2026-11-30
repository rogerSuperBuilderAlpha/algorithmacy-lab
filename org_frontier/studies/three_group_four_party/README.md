# Three-group rule, and the containment reading, on one-sided four-party rules

Follow-up to `revised_exclusive_set`. The three-group rule, and the containment reading it includes, had been scored only on one-sided five-party rules. This study pre-registered both on the 128 one-sided four-party rules of `four_party_ties` (seed 0) and computed new tie tables.

```
python org_frontier/studies/three_group_four_party/run.py --write --jobs 2
python org_frontier/studies/three_group_four_party/score.py --write
```

**Result: H2, H4 (vacuous), H5, and H6 held; H1 and H3 were refuted.** On 183 in-scope states, the three-group rule matched all 182 disjoint-union states and missed the one overlapping state, where it kept every true pair and added two extra pairs. No containment state appeared, so H4 held vacuously.

Files: [hypotheses.md](hypotheses.md) (commit `e557ee55`), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [results/score.json](results/score.json), [BACKLOG.md](BACKLOG.md).
