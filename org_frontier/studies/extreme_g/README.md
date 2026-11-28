# The extra factor g(ε) on the extreme votes

Pre-registered test of three claims about g, the extra factor beyond (1 − ε)^n on 1-of-n and n-of-n votes under
party-side flips ε (η = reading noise): where it starts, whether one curve fits all η, and whether it depends on n.
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/extreme_g/run.py --quick       # CI, ~5 s
python org_frontier/studies/extreme_g/run.py --write       # full run, ~4 min on 8 cores
python org_frontier/studies/extreme_g/posthoc.py --write
```

**Result:** g leaves 1 exactly at ε = η (H1 supported at η = 0.1 and 0.3); g is the same at n = 3, 4, 5 to 2.85e-14 (H3);
(1 − ε)^n holds below ε = η at n = 4, 5 (H4); one curve in (0.5 − ε)/(0.5 − η) is refuted (H2, spread up to 0.030577).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/explore.json](results/explore.json), [results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
