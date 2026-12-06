# gap_step_10000: bisect the jump of state 10000 at η = 0.15 between the two predicted windows

In #1197, state 10000 of (3,1,1,1) q=4 at η = 0.15 did not jump at the ones-class or zeros-class positions, but the already-measured window ends showed a change of cut type between them. This study bisects that interval. No position was predicted. Hypotheses were committed first (`34c3c98ad6308140f01f653dd5b71c3ed39ad536`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm`, per-state Φ from a single `sia` call.

- `hypotheses.md`: the case, two hypotheses, the stop-as-written control (MAJ4 at η = 0.25, ε = 0.4165 and 0.4168).
- `run.py`: control, bisection of (0.4791247, 0.4959177] to ≤ 10⁻⁶. `--quick` is the CI check; `--write` writes `results/results.json`. Φ values are cached under `/workspace/votes_scratch/cache/`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: `run.py` was written after the hypotheses commit. The starting window ends were measured in #1197.

```sh
python org_frontier/studies/gap_step_10000/run.py --quick
python org_frontier/studies/gap_step_10000/run.py --write
```
