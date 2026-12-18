# coalition_exit_voice_loyalty

Exact IIT-4.0 (PyPhi) formalization of Albert O. Hirschman's *Exit, Voice, and Loyalty* (1970) in a 4-node triadic platform coordination system `{Worker (W), Customer (C), Platform (P), Voice/Exit Channel (V)}`.

## Files

- `hypotheses.md` — Preregistered Controls C1–C3 and Hypotheses H1–H6 (committed before code).
- `study.py` — Exact IIT-4.0 sweep over 164 cells (125 symmetric 3D outside-option + 24 asymmetric exit + 15 peer-to-peer bypass) + PyPhi upstream audit.
- `FINDINGS.md` — Full results, tables, hypothesis verdicts, and PyPhi upstream bug audit.
- `BACKLOG.md` — Follow-up research runs and upstream PyPhi PR candidates.
- `results/summary.json`, `results/cells.csv`, `results/pyphi_audit.json` — Machine-readable outputs.

## Reproduce

```bash
# Fast verification (<20s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.coalition_exit_voice_loyalty.study --quick --jobs 2

# Full 164-cell exact run (~108s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.coalition_exit_voice_loyalty.study --jobs 2
```
