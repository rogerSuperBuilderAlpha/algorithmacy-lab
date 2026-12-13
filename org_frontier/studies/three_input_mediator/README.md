# three_input_mediator

All 256 mediator rules that read both parties and the mediator's own last state, `S' = f(W, C, S)`,
with parties copying S. Exact IIT-4.0, deterministic and with 10% flip noise.

```
python -m org_frontier.studies.three_input_mediator.run --write   # full run, a few minutes
```

Result in one line: **non-threshold (nonmonotone) mediators can bind the triad as tightly as AND (32 rules at
Φ 2.0); what caps Φ at 0.5 is having no AND-style slice, not being non-threshold.** H1, H2, H5 supported;
H3, H4 refuted.

Files: [`hypotheses.md`](hypotheses.md), [`run.py`](run.py), [`_core.py`](_core.py), [`FINDINGS.md`](FINDINGS.md),
[`results/`](results/).

<!-- nudge CI after directory bot commit -->
