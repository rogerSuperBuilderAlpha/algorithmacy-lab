# Rosas Ψ, Exact CCS-ΦID, and Directional-Cut TV vs. Exact IIT-4.0 Φ (`n = 3, 4`)

Compares exact IIT-4.0 whole-system `Φ` and full-core algorithmacy verdicts against Rosas et al. (2020) causal emergence `Ψ` / downward causation `Δ`, Kearney MaxCal `ψ` / `ϕ_ψ`, Hoel `EI_micro`, exact 16-atom CCS-`ΦID` (`Φ_R`, `Φ_WMS`, `STS`, total past-synergy), and the Wave 1/2 zero-PyPhi directional-cut feature `max_state_min_dircut_tv` across 234 structured `n = 3, 4` Boolean coordination systems (`D2`/`D3`, `ND-Auto`, `ND-Peer`, `ND-Cycle`, `SC-Rand`).

## Reproduce

```bash
# Fast CI check (controls C1/C2 + 8 live PyPhi anchors + committed CSV summary, ~10s)
/workspace/obgs-venv/bin/python -m org_frontier.studies.psi_phiid_vs_phi_n4_boundary.study --quick --jobs 2

# Full live rebuild of all 234 systems (~3.2 min with --jobs 2)
/workspace/obgs-venv/bin/python -m org_frontier.studies.psi_phiid_vs_phi_n4_boundary.study --rebuild --jobs 2
```

## Files

- `hypotheses.md` — Pre-registered panel, controls `C1`/`C2`, and hypotheses `H1`–`H6` (locked Commit 1).
- `study.py` — Exact IIT-4.0, Rosas `Ψ`/`Δ`, exact 16-atom CCS-`ΦID`, directional-cut TV, controls, and PyPhi audit.
- `FINDINGS.md` — Complete results, hypothesis verdicts (`H1 S, H2 S, H3 S, H4 R, H5 R, H6 S`), and PyPhi upstream audit.
- `results/panel_results.csv` — Per-system results for all 234 `n = 3, 4` systems.
- `results/summary.json` — Controls, AUC/Spearman tables, error-mode breakdowns, and verdicts.
- `results/pyphi_audit.json` — Structured PyPhi 4.0 upstream bug/performance/ergonomics audit.
