# Why are there only five shapes of pair sets?

`state_pattern_shapes` found that, for 864 in-scope states of 548 four-party lockstep classes, the set of pairwise
orders that a state's default verdict depends on is always one of five graphs: empty, one pair, two pairs sharing a
party, a star of three, or a four-cycle. This study asks whether those graphs are just the complete bipartite diagram
of two lists of parties read from the tied cause states. It is analysis only: it reuses the stored PyPhi tie tables of
`state_pattern_shapes` (no new PyPhi run). The rule was formed on the 128 no-symmetry classes of `numbering_anatomy`
and tested on the 548.

```
python org_frontier/studies/why_five_shapes/run.py --quick          # prints "classes 548"
python org_frontier/studies/why_five_shapes/run.py --write          # scores H1-H6, writes results/
python org_frontier/studies/why_five_shapes/posthoc.py --write      # post hoc: two-clause rule, four no-tie classes
```

**Result: four of six pre-registered predictions supported, two refuted.** Possible winners matched the
support-minimal strings in 864 of 864 states, and the three class-level readings (H4-H6) all held. The claim that the
two party lists are always disjoint, and that the feature graph is always the complete bipartite graph of those unions,
failed in 6 of 864 states. In those six the unions overlap, and a post-hoc two-clause rule that switches to
intersections of supports matches all 864.

Files: [hypotheses.md](hypotheses.md) (first pushed as commit `2420106b`), [FINDINGS.md](FINDINGS.md),
[results/results.json](results/results.json), [results/score.json](results/score.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
