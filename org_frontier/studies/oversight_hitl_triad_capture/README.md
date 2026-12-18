# oversight_hitl_triad_capture

Adds an explicit human oversight / auditor node `O` to irreducibly triadic `{W, S, C}` arrangements
(`n = 4`: `{W, S, C, O}`) across four canonical platform gates (`AND`, `OR`, `XOR`, matched-sign
asymmetric `VETO`) and four oversight regimes (passive audit-log, veto / kill-switch, sampled /
intermittent `p ∈ {0.0, 0.1, 0.25, 0.5, 0.75, 1.0}`, and co-determining oversight), using exact
IIT-4.0 PyPhi (`b78d0e342`).

```
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m org_frontier.studies.oversight_hitl_triad_capture.study --write --jobs 2   # full 132 systems (~81 s)
PYPHI_WELCOME_OFF=true /workspace/obgs-venv/bin/python -m org_frontier.studies.oversight_hitl_triad_capture.study --quick --jobs 2   # CI subset (~30 s)
```

- [`hypotheses.md`](hypotheses.md): pre-registered controls (C1–C2) and hypotheses (H1–H6), pushed before any PyPhi run (commit `9bb0127ae`)
- [`study.py`](study.py): full exact IIT-4.0 runner, tie-preserving complex census, and PyPhi upstream audit probes
- [`FINDINGS.md`](FINDINGS.md): complete results, hypothesis verdicts (`H1 S, H2 R, H3 R, H4 S, H5 S, H6 R`), and PyPhi upstream issue audit (including a newly discovered `StateUnreachableError` pickle bug)
- [`results/`](results/): `summary.json`, `systems.csv`, `pyphi_audit.json`
- [`BACKLOG.md`](BACKLOG.md): follow-up experiments

Plain-language post: [`substack/experiments/2026-12-17-oversight-hitl-triad-capture.md`](../../../substack/experiments/2026-12-17-oversight-hitl-triad-capture.md).
