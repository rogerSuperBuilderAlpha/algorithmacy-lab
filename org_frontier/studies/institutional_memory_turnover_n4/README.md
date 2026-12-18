# institutional_memory_turnover_n4

Exact IIT 4.0 study of member turnover and institutional memory in a 4-node triadic coordination system
`{Senior (S), Junior (J), Platform (P), Memory/Playbook (M)}` across 4 memory architectures (A1–A4),
2 coordination rules (`AND`, `XOR`), 2 turnover panels (`J_only`, `SJ_sym`), and 9 turnover rates
`p_turn ∈ {0.0, 0.05, 0.10, 0.20, 0.35, 0.50, 0.70, 0.85, 1.0}` at baseline execution noise `ε = 0.05`.

## Reproduce

```bash
# Quick CI check (< 30s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.institutional_memory_turnover_n4.study --quick --jobs 2

# Full 144-cell run (~2.7 min)
/workspace/obgs-venv/bin/python -m org_frontier.studies.institutional_memory_turnover_n4.study --write --jobs 2
```

## Files

- `hypotheses.md` — preregistered hypotheses H1–H6 and controls C1–C3 (Commit 1, pushed before code).
- `study.py` — exact IIT 4.0 PyPhi (`b78d0e342`) runner and PyPhi upstream audit diagnostics.
- `FINDINGS.md` — full verdicts, mechanisms, and PyPhi upstream issue audit.
- `BACKLOG.md` — follow-up questions opened by the refutations.
- `results/results.json`, `results/summary.csv`, `results/pyphi_audit.json` — exact outputs.
