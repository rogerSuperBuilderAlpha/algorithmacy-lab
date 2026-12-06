# r3r4_formula_test: does the fitted step formula for R3 and R4 hold at η = 0.05, 0.12 and 0.45?

Prospective test of ε* = 0.5 − η(1 − 2η)/(4 − 2η), fitted after the fact in `maj3_other_rules` at η = 0.10 … 0.40, now at three η never computed for R3 (weights (2,1,1), quota 2) or R4 (weights (2,1,1), quota 3). Hypotheses committed first (`4db1be2c26299186cb42e8ad5346c62036b78a77`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, whole Φ = largest Φ over reachable states.

- `hypotheses.md` — six predictions (formula values 0.4884615, 0.4757447, 0.4854839 written by hand first) and a stop-as-written control.
- `run.py` — control (R3 at η = 0.25), then bisection of the crossing at the three η for R3 and R4. `--quick` is the CI check (R3 at η = 0.45, ε = 0.485 and 0.486); `--write` writes `results/results.json`.
- `posthoc.py` — not pre-registered: every step of R3 whole Φ on ε = 0.400 … 0.499 (step 0.001) at the three η, each bisected to 10⁻⁶. `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` points were set after the full run (to bracket the η = 0.45 step; the two values are on the post-hoc grid). No result number is affected.

```sh
python org_frontier/studies/r3r4_formula_test/run.py --quick
python org_frontier/studies/r3r4_formula_test/run.py --write
python org_frontier/studies/r3r4_formula_test/posthoc.py --write
```
