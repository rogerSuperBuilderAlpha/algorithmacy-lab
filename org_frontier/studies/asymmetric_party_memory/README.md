# asymmetric_party_memory

Two parties with different memory rules (copy, and, or, toggle of own last bit with the mediator)
on an AND or OR mediator: 16 pairs × 2 mediators, deterministic and with 10% flip noise, exact IIT-4.0.

```
python -m org_frontier.studies.asymmetric_party_memory.run --write   # full run, about 10 s
```

Result in one line: **under AND, toggling memory binds only when both parties toggle (one toggling
party gives Φ 0); under OR, toggling never breaks the triad.** H1, H2, H5 supported; H3, H4 refuted.

Files: [`hypotheses.md`](hypotheses.md), [`run.py`](run.py), [`_core.py`](_core.py),
[`FINDINGS.md`](FINDINGS.md), [`results/`](results/).

<!-- nudge CI after directory bot commit -->
