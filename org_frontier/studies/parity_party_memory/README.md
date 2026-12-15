# parity_party_memory

Parity (XOR, XNOR) mediators with parties that remember: all 16 × 16 two-input party rules, plus AND as a
reference. 768 three-node forms, exact IIT-4.0, deterministic and with 10% flip noise.

```
python -m org_frontier.studies.parity_party_memory.run --write   # full run
python -m org_frontier.studies.parity_party_memory.summarize     # exploratory tables
python -m org_frontier.studies.parity_party_memory.run --quick   # deterministic only (CI)
```

Result in one line: **party memory can lift a parity triad from Φ 0.5 to 1.0 (64 of 144 pairs), but in every
such form a two-node pair is the tighter unit (Φ 2.0)**; 44 of 144 break to 0. H1, H3, H5 supported; H2, H4 refuted.

Files: [`hypotheses.md`](hypotheses.md), [`run.py`](run.py), [`summarize.py`](summarize.py), [`_core.py`](_core.py),
[`FINDINGS.md`](FINDINGS.md), [`results/`](results/).

<!-- nudge CI after directory bot commit -->
