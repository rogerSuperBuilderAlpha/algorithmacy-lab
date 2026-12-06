# A closed formula for the unanimous-state numbers, and why the two placements pair up

Item 1 of `unanimous_repertoires/BACKLOG.md`. Pre-registered formulas for the people-side and
coordinator-side cause and effect φ of "any yes" and "all yes" rules at the unanimous state, tested on
n = 2 to 6 people and error rates 0 to 0.45, under both placements.

```
python org_frontier/studies/noise_formula/run.py --quick   # CI subset, ~4 s
python org_frontier/studies/noise_formula/run.py --write   # full grid, ~45 s
```

**Result:** the formula n · (1 − r)^n · (1 + log2(1 − r)) matched the people-side effect φ and the
coordinator-side cause φ in 28 of 28 cells each, which is why the two always pair up. Adding a person raises it
only while r < 1/(n + 1) (post-hoc). Three hypotheses about the coordinator-side partition (H6–H8) were refuted, each only by two-party cells.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
