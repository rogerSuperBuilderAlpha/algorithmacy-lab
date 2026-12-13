# listening_vs_speaking_noise

Noise on a single directed link of the canonical AND triad: the mediator *mishearing* a party
(party → mediator) versus the party *mis-copying* the mediator (mediator → party), in three 8 × 8
grids, exact IIT-4.0.

```
python -m org_frontier.studies.listening_vs_speaking_noise.run --write   # full run, 192 cells, a few minutes
python -m org_frontier.studies.listening_vs_speaking_noise.run --quick   # controls only
```

Result in one line: **mishearing costs exactly as much as mis-copying; the equal-noise ridge appears
when both noisy links go into the mediator or sit on one party's loop, and disappears when they lie on
the path W → S → C.** H1, H2, H4 supported; H3, H6 refuted; H5 refuted as predicted.

Files: [`hypotheses.md`](hypotheses.md), [`run.py`](run.py), [`_core.py`](_core.py),
[`FINDINGS.md`](FINDINGS.md), [`results/`](results/).

<!-- nudge CI after directory bot commit -->
