# Why does 11110 point at opposite states in the two setups?

`why_on_mass_is_one` backlog item 1. The only off-state that can turn the learner on produces 00001 and 10001 in "and" but 01111 and 11111 in "or", with the same chances. This study asks whether that is because the parties turn off in "and" and stay on in "or", while S does the same thing in both setups.

```
python org_frontier/studies/why_11110_points_opposite/run.py --quick   # CI: stored φ, MIP, incoming φ = 0 at 00001, and the published off-score at 00000, ~5 s
python org_frontier/studies/why_11110_points_opposite/run.py --write   # 11110 in six networks, ~5 s after the control
```

The CI quick check is narrower than the full run: it recomputes the control cell ((2,1) "and" e = 0.0) only.

**Result: H1–H4 all held.** In "and" e = 0.0, each party turns off from 11110. In "or" e = 0.5, each party stays on. The next-state list therefore lands entirely on {00001, 10001} or {01111, 11111}. P(S next = 1 | 11110) is the same in both setups for a given pair, which is why the chances match.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
