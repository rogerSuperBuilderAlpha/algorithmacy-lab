# maj3_second_upsteps: does three-party majority have a second up-step, and is its first up-step a factor of 3?

MAJ3 = weights (1,1,1), quota 2. Up-step-only finder of `r3r4_upstep_finder` (grid 0.0025 over ε = 0.4000 … 0.4975, up-step ratio > 1.05, bisection to 10⁻⁶) at η = 0.08, 0.18, 0.27, 0.38, 0.44. Hypotheses committed first (`fdf96a140df4c48d0180507bebf45a13db72e273`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, whole Φ = largest Φ over reachable states.

- `hypotheses.md`: three predictions, the method, a stop-as-written control (MAJ3 at η = 0.25, ε = 0.43 and 0.445).
- `run.py`: control, then the finder at the five η, plus whole Φ at both ends of each bracket (the jump factor). `--quick` is the CI check (MAJ3 at η = 0.27, ε = 0.4375 and 0.4385, either side of the predicted step); `--write` writes `results/results.json`. Partial results are cached under `/workspace/votes_scratch/cache/`, so an interrupted run resumes.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` points were chosen before the full run but their values were printed after it (no result affected).

```sh
python org_frontier/studies/maj3_second_upsteps/run.py --quick
python org_frontier/studies/maj3_second_upsteps/run.py --write
```
