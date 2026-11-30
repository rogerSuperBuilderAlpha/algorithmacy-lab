# five_party_joint_cut: where the all-on state of (3,1,1,1,1) jumps from a three-light-voter cut to the full split

A closed formula, read from the transition table, for the later jump of state 111111 on the rule (3,1,1,1,1), quota 4. In #1214 the ones-class window had no jump; the cheapest cut was already a joint cut of three light voters. This study tests the predicted later jump to the full split, at η = 0.10, 0.15, 0.20 and 0.30. The raw jump factor is 5/3, not 5. Hypotheses were committed first (`5d5fde58cad29935e4a296d412e851333d591551`). Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm`, per-state Φ from a single `sia` call.

- `hypotheses.md`: the derivation, four cases, five hypotheses, the stop-as-written control.
- `derivation.py`: table-only solver (no sia).
- `run.py`: written after the hypotheses commit. `--quick` is the CI check; `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `FINDINGS.md`, `BACKLOG.md`.

```sh
python org_frontier/studies/five_party_joint_cut/derivation.py
python org_frontier/studies/five_party_joint_cut/run.py --quick
python org_frontier/studies/five_party_joint_cut/run.py --write
```
