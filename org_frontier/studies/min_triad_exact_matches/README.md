# Are the two equal min-triad scores exact matches?

Follow-up to `min_triad_core_loss` backlog item 3, still open after `min_triad_fine_window`.
The earlier studies reported, to six digits, that uniform r = 0.40 matches ordinal r = 0.75
(0.610558) and that uniform r = 0.50 matches uniform r = 1.00 (0.292481). This study
recomputes just those four cells and tests whether the equalities hold at 1e-12.

Hypotheses are fixed in [hypotheses.md](hypotheses.md). Run from the repo root:

```
python org_frontier/studies/min_triad_exact_matches/run.py [--quick] [--write]
```

`--quick` is the whole study (the four cells). Exact IIT 4.0 on the multivalued overlay
`third_party/pyphi_iit4_mv`.
