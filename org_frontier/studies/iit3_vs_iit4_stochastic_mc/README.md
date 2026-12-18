# IIT 3.0 vs IIT 4.0 Major-Complex & Non-Binding Disagreements Under Execution Noise

Follow-up to `org_frontier/studies/iit3_vs_iit4_4096` (PR #1571). Tests how uniform bit-flip execution noise `ε ∈ {0.0, 0.001, 0.01, 0.05, 0.10, 0.20}` affects:
1. The 240-form (7-orbit) exact 3-node vs 2-node major-complex ties in IIT 4.0.
2. The 0/40 strict major-complex overlap on the 40 all-links-live strict-mediation forms.
3. The 288-form (7-orbit) strongly connected non-binding gap (`Φ_3 > 0, Φ_4 = 0`).
4. The 120-form (3-orbit) IIT-4.0-only XOR strict major-complex forms.

## Files
- `hypotheses.md` — Pre-registered hypotheses locked in Commit 1 before any code ran.
- `run_iit3.py` — Standalone IIT 3.0 runner (`PyPhi 1.2.0`, Python 3.9).
- `analyze.py` — IIT 4.0 runner (`PyPhi b78d0e342`, stub `graphillion`) + full comparison & `--ci` verifier.
- `FINDINGS.md` — Complete results, hypothesis verdicts, mechanism of the 1.0-bit discontinuity, and PyPhi upstream audit.
- `BACKLOG.md` — Follow-up research and upstream PyPhi PR items.
- `results/` — `iit3_results.json`, `results.json`, `panel_a_strict_mediation.csv`, `panel_b_orbits.csv`, `analyze_output.txt`, `pyphi_audit.json`.
