# five_party_weighted: the ones-class formula on three new five-party weighted rules

Tests the table formula for the all-on step on uneven five-party rules (six-node systems). Hypotheses were committed first (`3ae7a50e9e3003104c5616c16c6629666f66e0d7`). Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm`, per-state Φ from a single `sia` call.

- `hypotheses.md`: four cases, five hypotheses, the stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `derivation.py`: table-only predictions (no sia).
- `run.py`: written after the hypotheses commit. `--quick` is the CI check; `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `FINDINGS.md`, `BACKLOG.md`.

```sh
python org_frontier/studies/five_party_weighted/derivation.py
python org_frontier/studies/five_party_weighted/run.py --quick
python org_frontier/studies/five_party_weighted/run.py --write
```
