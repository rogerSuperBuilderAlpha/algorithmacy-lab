# maj3_other_rules: do other three-party rules have the MAJ3 boundary step?

Tests four other three-party rules for a whole-Φ step in the flip noise ε (0.400 … 0.495) at η = 0.15, 0.25, 0.30: R1 = weights (1,1,1) quota 1, R2 = (1,1,1) quota 3, R3 = (2,1,1) quota 2, R4 = (2,1,1) quota 3. Hypotheses committed first (`4c65878c329e351485d5487bf8db7099e6d4aa6d`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`.

- `hypotheses.md` — six predictions and a stop-as-written control.
- `run.py` — control, then 240 points. `--quick` is the CI check (R3 at η = 0.25, ε = 0.46 and 0.465); `--write` writes `results/results.json`.
- `posthoc.py` — not pre-registered: R3 and R4 step located to 10⁻⁶ at η = 0.10 … 0.40; end-region values for R1 and R2. `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the `--quick` branch was changed after the full run (from R1 at ε = 0.40 and 0.495 to R3 at ε = 0.46 and 0.465) so that CI shows a step; no result number is affected.

```sh
python org_frontier/studies/maj3_other_rules/run.py --quick
python org_frontier/studies/maj3_other_rules/run.py --write
python org_frontier/studies/maj3_other_rules/posthoc.py --write
```
