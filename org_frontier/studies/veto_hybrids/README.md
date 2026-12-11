# Veto-plus-quorum votes at five parties

Pre-registered test, at five parties (six nodes), of whether the strongest part of a "P1 must say yes and k of the
others must too" vote is the coordinator with the vetoer, not a fixed multiple of the whole. Six rules, η = 0.05 and
0.2, exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/veto_hybrids/run.py --quick   # CI: prints R for the six rules, ~5 s
python org_frontier/studies/veto_hybrids/run.py --write   # 12 six-node cases, ~5 min on 8 cores
```

**Result:** H1–H7 all supported. Single-veto rules: top part is exactly {S,P1}, ratio 50.32–2197.48 against R = 5–15,
falling with noise. Double-veto rules: top part {S,P1,P2}, ratios 33.18–7982.02 against R = 4–7. AND5: ratio 1.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[BACKLOG.md](BACKLOG.md).
