# maj3_boundary_test: does the MAJ3 boundary ε* = 0.5 − 0.5·η + η² hold at other η?

Prospective test of the closed form fitted in `maj3_jump_location` (at η = 0.19, 0.20, 0.21) at η = 0.15, 0.25 and 0.30, plus the second crossing at ε = 0.44 near η = 0.30 and a no-step check at ε = 0.43. Hypotheses committed first (`9b2f0bdcc579df98f0cf8f494b89cd3778812445`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), MAJ3 = weights (1,1,1), quota 2, reading noise η, flip noise ε.

- `hypotheses.md` — seven predictions and a stop-as-written control.
- `run.py` — control, then ε grid 0.400 … 0.480 at the three η, η grid 0.280 … 0.340 at ε = 0.44, η grid 0.10 … 0.40 at ε = 0.43, and bisection to 10⁻⁶. `--quick` is the CI check (η = 0.25 at ε = 0.43 and 0.445); `--write` writes `results/results.json`.
- `posthoc.py` — not pre-registered: the same step-and-bisect at η = 0.05, 0.10, 0.20, 0.35, 0.40. `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: I ran `--quick` once before the full run (two points at η = 0.25: Φ = 0.025077 at ε = 0.43 and 0.062869 at ε = 0.445, low and high either side of the predicted 0.4375). No prediction was changed afterwards.

```sh
python org_frontier/studies/maj3_boundary_test/run.py --quick
python org_frontier/studies/maj3_boundary_test/run.py --write
python org_frontier/studies/maj3_boundary_test/posthoc.py --write
```
