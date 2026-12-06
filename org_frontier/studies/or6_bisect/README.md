# or6_bisect: the OR6 switch to better than 10⁻⁶

Bisects the OR6 quiet-state switch (S plus six parties, any one yes is enough) inside the 0.0001 cell found by `or_switch_fine4`, and updates the steps of 1/x per added voter. Hypotheses committed first (`6f6a2e80e5712dfcb0e8c03fde0b835a3c07f997`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm((1,)*6, 1, x, 0)`.

- `hypotheses.md` — seven predictions and a stop-as-written control.
- `run.py` — control, then three rounds of seven interior points (parallel sectioning, bracket cut in 8 per round), quiet state only. `--quick` is the CI check (OR5 quiet state at x = 0.29164 and 0.29165); `--write` writes `results/results.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: I ran `--quick` once before the full run (OR5 only, inside the already-known bracket; it printed quiet Φ 0.448150 at 0.29164 and −0.195208 at 0.29165). It touched no OR6 point.

```sh
python org_frontier/studies/or6_bisect/run.py --quick
python org_frontier/studies/or6_bisect/run.py --write
```
