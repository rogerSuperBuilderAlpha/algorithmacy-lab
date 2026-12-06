# maj4_boundary_scan: where does four-party majority (MAJ4, quota 3) step up in the flip noise?

MAJ4 = weights (1,1,1,1), quota 3 (three of four). Scan of whole Φ over ε = 0.4000 … 0.4975 at η = 0.25 and 0.30 with the up-step-only finder of `r3r4_upstep_finder`, plus a check of the bit-flip duality (quota 2 against quota 3). Hypotheses committed first (`15aceb0a0111304c5ce4bc55d8d9e11c258aa5eb`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, whole Φ = largest Φ over reachable states.

- `hypotheses.md`: six predictions, the method, a stop-as-written control (MAJ3 at η = 0.25, ε = 0.43).
- `run.py`: control, then quota 3 on 40 grid points at each η, bisection of each up-step, quota 2 at η = 0.25. `--quick` is the CI check (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168, either side of the step); `--write` writes `results/results.json` (about 40 minutes under load).
- `posthoc.py`: not pre-registered: the divisor D = η(1−2η)/(0.5−ε) each up-step implies (reads `results/results.json`). `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` points were chosen after the full run (no result affected).

```sh
python org_frontier/studies/maj4_boundary_scan/run.py --quick
python org_frontier/studies/maj4_boundary_scan/run.py --write
python org_frontier/studies/maj4_boundary_scan/posthoc.py --write
```
