# maj5_boundary_scan: does five-party majority have a whole-Φ step in the flip noise ε?

One-η scan (η = 0.25, ε = 0.400 … 0.495, 20 points) of MAJ5 = weights (1,1,1,1,1), quota 3, then the one step in 0.400 … 0.480 bisected to 10⁻⁶ by 8-point multi-section. Hypotheses committed first (`65077e5dce3283e1e53b0682610bab24aae16645`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, whole Φ = largest Φ over reachable states.

- `hypotheses.md` — seven predictions and a stop-as-written MAJ3 control.
- `run.py` — control, 20-point grid, multi-section (about 25 minutes under load: MAJ5 costs about 130 s per point). `--quick` is the CI check (MAJ3 at η = 0.25, ε = 0.43 and 0.445: seconds; MAJ5 is too slow for CI); `--write` writes `results/results.json`.
- `posthoc.py` — not pre-registered: compares the bracket with 0.5 − η(1 − 2η)/(n − 1) (reads `results/results.json`). `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` CI check runs MAJ3 (the control), not MAJ5, because one MAJ5 point is slower than the CI limit. No result number is affected.

```sh
python org_frontier/studies/maj5_boundary_scan/run.py --quick
python org_frontier/studies/maj5_boundary_scan/run.py --write
python org_frontier/studies/maj5_boundary_scan/posthoc.py --write
```
