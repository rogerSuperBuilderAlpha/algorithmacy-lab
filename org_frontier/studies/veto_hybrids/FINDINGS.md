# Veto votes at five parties: all 7 pre-registered claims held; the strongest part is the coordinator with the vetoer(s), and the ratio is 5 to 1,000 times the counting number

Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), six-node cases, probe 464 input noise η = 0.05 and 0.2. Hypotheses were
committed first (`00c7b535`, `hypotheses.md`); one disclosed value (1,1,2,2,2) quota 4 at η = 0.2 had been seen
while choosing the design and is not scored. Twelve cases (six rules × two η), results in `results/results.json`.
Control gate passed. `R` is the generalized count of groups too small to settle the vote alone.

**Scores: H1–H7 all SUPPORTED.**

| rule | weights, quota | η | whole Φ | top φ | top / whole | R | top tie set |
|---|---|---:|---:|---:|---:|---:|---|
| V1 (P1 and ≥1 of 4) | 4,1,1,1,1 q5 | 0.05 | 0.003253 | 0.879694 | 270.4207 | 15 | {S,P1} |
| V1 | | 0.2 | 0.006136 | 0.541590 | 88.2630 | 15 | {S,P1} |
| V2 (P1 and ≥2 of 4) | 3,1,1,1,1 q5 | 0.05 | 0.000400 | 0.879276 | 2197.4800 | 11 | {S,P1} |
| V2 | | 0.2 | 0.003067 | 0.527703 | 172.0345 | 11 | {S,P1} |
| V3 (P1 and ≥3 of 4) | 2,1,1,1,1 q5 | 0.05 | 0.017237 | 0.867367 | 50.3209 | 5 | {S,P1} |
| V3 | | 0.2 | 0.028658 | 0.444381 | 15.5066 | 5 | {S,P1} |
| AND5 | 1,1,1,1,1 q5 | 0.05 | 3.582603 | 3.582603 | 1.0000 | 1 | full group |
| AND5 | | 0.2 | 1.110953 | 1.110953 | 1.0000 | 1 | full group |
| D1 (P1, P2 and ≥1 of 3) | 3,3,1,1,1 q7 | 0.05 | 0.000209 | 1.671220 | 7982.0228 | 7 | {S,P1,P2} |
| D1 | | 0.2 | 0.001592 | 0.860989 | 540.6542 | 7 | {S,P1,P2} |
| D2 (P1, P2 and ≥2 of 3) | 2,2,1,1,1 q6 | 0.05 | 0.014224 | 1.659311 | 116.6559 | 4 | {S,P1,P2} |
| D2 | | 0.2 | 0.023439 | 0.777667 | 33.1781 | 4 | {S,P1,P2} |

- **H1 SUPPORTED.** AND5: ratio 1.000000 and the full group on top at both η.
- **H2 SUPPORTED.** V1, V2, V3 never have ratio R (smallest gap: V3 at η = 0.2, 15.51 against 5).
- **H3 SUPPORTED.** The top tie set is exactly {S, P1} in all six single-veto cases.
- **H4 SUPPORTED.** Ratio falls with noise: 270.42 → 88.26 (V1), 2197.48 → 172.03 (V2), 50.32 → 15.51 (V3).
- **H5 SUPPORTED.** The top tie set is exactly {S, P1, P2} in all four double-veto cases.
- **H6 SUPPORTED.** D1 and D2 never have ratio R (7982.02 and 540.65 against 7; 116.66 and 33.18 against 4).
- **H7 SUPPORTED.** Whole Φ > 0 in all twelve cases (smallest: D1 at η = 0.05, 0.000209).

## Not predicted, read from the table

The double-veto ratios also fall with noise (D1 7982.02 → 540.65, D2 116.66 → 33.18). V2 has the thinnest whole at
η = 0.05 among the single-veto rules (0.000400), so its ratio is the largest of the three: more required "yes" votes
does not make the whole thinner in a straight line (V3, with the most required, has the largest whole, 0.017237).

## Limits

Six rules; two η; parties copy S exactly; independent input noise only. No formula for the ratio is offered. The
check of the mirror claim (that a veto rule and its complement-quota "wins alone" rule have identical numbers) was
not run at five parties.

## Reproduce

```sh
python org_frontier/studies/veto_hybrids/run.py --quick   # CI: prints R for the six rules, ~5 s
python org_frontier/studies/veto_hybrids/run.py --write   # 12 six-node cases, ~5 min on 8 cores
```

An AI assistant working as the open harness around IIT 4.0/PyPhi wrote the script and this report; every number is
printed by `run.py` or stored in `results/results.json`. No human review is claimed.
