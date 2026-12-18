# asymmetric_party_noise

The canonical AND triad with different noise on the two parties (8 × 8 grid), at two mediator
noise levels, exact IIT-4.0.

```
python -m org_frontier.studies.asymmetric_party_noise.run --write   # full run, about a minute
```

Result in one line: **whole Φ peaks where the two parties are equally noisy; a mismatch costs more
than the noise itself, and adding noise to the cleaner party raises Φ.** H1–H3 and H5 supported;
H4 refuted.

Files: [`hypotheses.md`](hypotheses.md), [`run.py`](run.py), [`_core.py`](_core.py),
[`FINDINGS.md`](FINDINGS.md), [`results/`](results/).

<!-- nudge CI after directory bot commit -->
