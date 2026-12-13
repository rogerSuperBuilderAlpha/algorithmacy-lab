# triad_gate_census

Every two-input mediator gate (16) against every way the two parties can read the mediator
(straight or inverted, 4): 64 three-party forms, exact IIT-4.0, deterministic and with 10% flip
noise.

```
python -m org_frontier.studies.triad_gate_census.run --write   # full run, about 20 s
```

Result in one line: **the triad binds exactly when the sign flips around the two parties' loops
agree (u = v): Φ 2.0 vs 0 on all 32 AND-type forms**, which explains the atlas's D1 and D4 misses;
noise does not rescue a mismatch. H1, H2, H4, H5 supported; H3 refuted (the dropped party is a tie).

Files: [`hypotheses.md`](hypotheses.md), [`run.py`](run.py), [`_core.py`](_core.py),
[`FINDINGS.md`](FINDINGS.md), [`results/`](results/).

<!-- nudge CI after directory bot commit -->
