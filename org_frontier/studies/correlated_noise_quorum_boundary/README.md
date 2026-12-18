# correlated_noise_quorum_boundary

Maps the exact `(η, ρ)` phase boundary where the full-group subsystem (`SP1P2P3P4` at `n = 4`, `SP1P2P3` at `n = 3`) enters `top_ties` across all 10 interior monotone weighted-quorum classes under correlated input noise. Follow-up to [`weighted_quorum_correlated_noise`](../weighted_quorum_correlated_noise/) (PR #1577).

## Quick Reproduction

```bash
# Fast deterministic CI check (< 25 s)
python -m org_frontier.studies.correlated_noise_quorum_boundary.study --quick

# Full 264-cell exact IIT-4.0 sweep (~15 min with --jobs 2)
python -m org_frontier.studies.correlated_noise_quorum_boundary.study --write --jobs 2
```

## Key Files

- `hypotheses.md` — Pre-registered H1–H6 and C1–C2 (Commit 1: `6cd65348`).
- `study.py` — Two-tier exact IIT-4.0 sweep, tied system-state robustness audit, and PyPhi upstream audit.
- `FINDINGS.md` — Phase maps, verdicts (H4–H6 supported; H1–H3 refuted), `3221q4` coalition break, and PyPhi upstream audit.
- `BACKLOG.md` — Follow-up lines opened by the phase-boundary findings.
- `results/` — `summary.csv`, `results.json`, `pyphi_audit.json`, and `run_output.txt`.
