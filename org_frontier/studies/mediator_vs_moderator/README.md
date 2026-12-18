# mediator_vs_moderator

Mediator (the parties reach each other only through S) against moderator (the parties act on
each other directly and S changes the link), eight three-party forms, exact IIT-4.0,
deterministic and with 10% flip noise.

```
python -m org_frontier.studies.mediator_vs_moderator.run --write   # full run, under a minute
```

Result in one line: **a moderator that reads both parties binds three times as tightly as a
mediator (Φ 6.0 vs 2.0), and it is the same form as a mediator plus a direct link; a moderator that
never reads the parties is never part of the whole.** H2–H4 supported; H1, H5, H6 refuted.

Files: [`hypotheses.md`](hypotheses.md), [`run.py`](run.py), [`_core.py`](_core.py),
[`FINDINGS.md`](FINDINGS.md), [`results/`](results/).

<!-- nudge CI after directory bot commit -->
