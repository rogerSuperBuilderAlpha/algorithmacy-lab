# Where the party-noise factor stops holding

Follow-up to `majority_factor_split` (item 2 of its backlog: the 0.648 ratio) and `party_noise_factor`.
Pre-registered ε grid for eight rules: does the factor Φ(η, ε) = Φ(η, 0) / (1 + (ε / (1 − ε))^n) stop at a
rule-specific noise level? 89 cases, exact IIT 4.0 Φ (PyPhi pin `b78d0e342`).

```
python org_frontier/studies/factor_crossover/run.py --quick       # CI subset, ~15 s
python org_frontier/studies/factor_crossover/run.py --write       # full run, ~10 min on 8 cores
python org_frontier/studies/factor_crossover/posthoc.py --write   # post-hoc table from results.json
```

**Result:** H1 (ε = 0.5 gives 0), H2 (one crossover per rule) and H6 supported; H3, H4 and H5 refuted.
**Post-hoc:** at ε ≤ 0.4 the measured ratio Φ(η, ε) / Φ(η, 0) equals min(1 / (1 + (ε/(1 − ε))^n), R (1 − ε)^n)
in 54 of 55 points, with R the counting-law number (the 0.648 for 2-of-4 is 5 × 0.6^4). A pre-registered test
on new rules is `factor_branches`.

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json),
[results/posthoc.json](results/posthoc.json), [BACKLOG.md](BACKLOG.md).
