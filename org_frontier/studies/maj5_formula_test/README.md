# maj5_formula_test: does ε* = 0.5 − η(1−2η)/(n−1) predict the five-party majority step at η = 0.15 and 0.30?

Prospective test, for MAJ5 (weights (1,1,1,1,1), quota 3), of the formula that fitted MAJ3 (n = 3) and the one MAJ5 bracket known at η = 0.25 (n = 5). Pre-registered method: a window ε* ± 0.004, an up-step required at the window ends (b/a > 1.5), 8-point multi-section for 4 rounds. Hypotheses committed first (`2a88246ea116875c68fdf5ee83b72fc77fdf06da`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, whole Φ = largest Φ over reachable states.

- `hypotheses.md`: five predictions, the window method, a stop-as-written control (MAJ5 at η = 0.25, ε = 0.465 and 0.470).
- `run.py`: control, then the window finder at η = 0.15 and 0.30. `--quick` is the CI check (prints the two predicted values and recomputes the MAJ3 control point); `--write` writes `results/results.json`.
- `posthoc.py`: not pre-registered: a 20-point MAJ5 scan at η = 0.15 over ε = 0.400 … 0.495, the up-step it finds and its bracket, and the implied divisor D = η(1−2η)/(0.5−ε) at the three MAJ5 η known. `results/posthoc.json` (about 40 minutes under load).
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: a first version of `posthoc.py` restricted its search to ε ≤ 0.480 and so found nothing; I killed it, fixed the range to the whole grid and reran (the up-step is in 0.480 to 0.485). The `--quick` lines were chosen after the full run (no result affected).

```sh
python org_frontier/studies/maj5_formula_test/run.py --quick
python org_frontier/studies/maj5_formula_test/run.py --write
python org_frontier/studies/maj5_formula_test/posthoc.py --write
```
