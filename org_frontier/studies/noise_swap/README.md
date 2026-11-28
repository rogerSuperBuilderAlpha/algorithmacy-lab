# Swapping reading noise and party flips

Pre-registered test of W(η, ε) = (1 − min(η, ε))^n W(max(η, ε), 0) on OR3, AND3, OR4, AND4, OR5 (the extra factor g on
extreme votes when the flip rate is above the reading noise), plus the symmetry W(η, ε) = W(ε, η) on MAJ3 and (1,1,2) q2.
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/noise_swap/run.py --quick   # CI, ~5 s
python org_frontier/studies/noise_swap/run.py --write   # full run
python org_frontier/studies/noise_swap/posthoc.py --write
```

**Result:** H4, H5 supported; H1 (18/20), H2 (9/12), H3 (11/16) refuted. The law held at 16 of 16 pairs with η > ε and
at 11 of 16 with ε > η; measured Φ was never below it.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
