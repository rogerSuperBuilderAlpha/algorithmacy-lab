# early_offset_formula: a table formula for why two states sometimes jump early

A closed formula, read from the transition table, for the early offsets of states 01111 and 10000 on the rule (3,1,1,1), quota 4. It is tested at new reading-noise values η = 0.10 and η = 0.20. Hypotheses were committed first (`59e47787f97007991b9d5b3ed29c853138642249`). Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm`, per-state Φ from a single `sia` call.

- `hypotheses.md`: the derivation, four cases, five hypotheses, the stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `derivation.py`: table-only solver (no sia).
- `run.py`: written after the hypotheses commit. `--quick` is the CI check; `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `FINDINGS.md`, `BACKLOG.md`.

```sh
python org_frontier/studies/early_offset_formula/derivation.py
python org_frontier/studies/early_offset_formula/run.py --quick
python org_frontier/studies/early_offset_formula/run.py --write
```
