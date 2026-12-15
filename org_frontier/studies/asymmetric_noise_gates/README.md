# asymmetric_noise_gates

Does the equal-noise ridge from `asymmetric_party_noise` (PR #1419) hold for other mediator rules?
The same 8 × 8 party-noise grid on AND, OR, XOR and majority mediators, exact IIT-4.0.

```
python -m org_frontier.studies.asymmetric_noise_gates.run --write   # full run, 256 cells, a few minutes
python -m org_frontier.studies.asymmetric_noise_gates.run --quick   # controls only
```

Result in one line: **AND, OR and majority give the same Φ in every cell and all peak where the two
parties are equally noisy; XOR ignores one party's noise up to 0.2 and has no ridge there.** H1–H3 and
H5 supported; H4 and H6 refuted.

Files: [`hypotheses.md`](hypotheses.md), [`run.py`](run.py), [`_core.py`](_core.py),
[`FINDINGS.md`](FINDINGS.md), [`results/`](results/).

<!-- nudge CI after directory bot commit -->
