# maj3_jump_location: where does the MAJ3 score jump at flip noise 0.44?

Locates the jump in whole Φ of MAJ3 that `majority_eta_curve` found between η = 0.15 and 0.20 at ε = 0.44, and asks how it depends on ε. Hypotheses committed first (`38a8acc0898258d37b5ea601fefce33a1e5e830c`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), MAJ3 = weights (1,1,1), quota 2, reading noise η, flip noise ε.

- `hypotheses.md` — seven predictions.
- `run.py` — ε ∈ {0.31, 0.34, 0.37, 0.40, 0.44, 0.48} × η = 0.10 … 0.30 (0.01 steps) plus a 0.001 refinement at each jump. `--quick` is the CI check; `--write` writes `results/results.json`.
- `posthoc.py` — not pre-registered: the jump is a boundary curve in (η, ε); bisection at three η values.
- `FINDINGS.md`, `BACKLOG.md`.

```sh
python org_frontier/studies/maj3_jump_location/run.py --quick
python org_frontier/studies/maj3_jump_location/run.py --write
python -m org_frontier.studies.maj3_jump_location.posthoc --write
```
