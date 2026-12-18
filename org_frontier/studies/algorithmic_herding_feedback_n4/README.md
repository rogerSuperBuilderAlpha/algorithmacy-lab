# Algorithmic Herding vs. Personalization in a 4-Node Recommender System (`algorithmic_herding_feedback_n4`)

Exact IIT-4.0 PyPhi study of a 4-node recommender-mediated social system `{U1, U2, R, C}` (two users, a recommender `R`, and a shared popularity/trend feed `C`) across a 100-cell `(p, h, ε)` grid plus deterministic structural boundary controls (`B1` exogenous broadcast, `B2` herding lockstep, `B3` siloed dyads, `B4` balanced tetradic XOR).

## How to Run

```bash
# Full 102-cell run (~103s with --jobs 2)
/workspace/obgs-venv/bin/python org_frontier/studies/algorithmic_herding_feedback_n4/study.py --jobs 2

# Fast CI reproduction (~17s with --jobs 2)
/workspace/obgs-venv/bin/python org_frontier/studies/algorithmic_herding_feedback_n4/study.py --quick --jobs 2 --no-write
```

## Key Outputs

- `hypotheses.md` — Preregistered H1–H6 and controls C1–C3.
- `FINDINGS.md` — Complete verdicts, exact tables, stochastic-resonance analysis, and 4 PyPhi upstream issue candidates.
- `results/summary.json`, `results/cells.csv`, `results/states.csv`, `results/pyphi_audit.json`.
