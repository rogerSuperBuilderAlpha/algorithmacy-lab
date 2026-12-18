# SIA Precision Discontinuity Map (PyPhi 4.0)

Systematic empirical census and upstream-PR prototype investigating the `pyphi.config.PRECISION`-dependent jump discontinuity in `pyphi/new_big_phi/__init__.py:291-295` (`sia_minimization_key`), discovered during PR #1574 (`iit3_vs_iit4_stochastic_mc`).

## Reproduce

From the repository root using the pinned PyPhi 4.0 environment (`b78d0e342`):

```bash
# Fast CI verification (~25s)
PYPHI_WELCOME_OFF=true PYTHONPATH=. /workspace/obgs-venv/bin/python \
  org_frontier/studies/sia_precision_discontinuity_map/study.py --quick --jobs 2

# Full census (all 112 3-node orbits = 4,096 forms + 40 n=4 forms, ~10 min)
PYPHI_WELCOME_OFF=true PYTHONPATH=. /workspace/obgs-venv/bin/python \
  org_frontier/studies/sia_precision_discontinuity_map/study.py --write --jobs 2
```

## Key Artifacts

- `hypotheses.md` — Pre-registered falsifiable hypotheses H1–H6 and controls C1–C3 (locked in Commit 1).
- `study.py` — Full sweep across `PRECISION ∈ {4, 6, 8, 10, 12, 15}` × `ε ∈ {0.0, 1e-9, 1e-6, 1e-4, 1e-2}` + H3 mechanism classifier + Panel C patch verification.
- `FINDINGS.md` — Complete empirical findings, hypothesis verdicts, and PyPhi upstream audit.
- `results/summary.json` — Machine-readable summary of all panels, controls, and verdicts.
- `results/panel_a_3node_orbits.csv` & `panel_a_3node_orbits.json` — Per-orbit results for all 112 3-node orbits.
- `results/panel_b_n4_forms.csv` & `panel_b_n4_forms.json` — Per-form results for all 40 stratified `n = 4` networks.
- `results/upstream_patch_preview.diff` — Clean unified diff for `pyphi/new_big_phi/__init__.py`.
- `results/test_sia_precision_reproducer.py` — Standalone pytest reproducer for upstream PyPhi.
- `results/pyphi_audit.json` — Structured PyPhi 4.0 upstream issue log (`PYPHI4-PREC-1..4`).
