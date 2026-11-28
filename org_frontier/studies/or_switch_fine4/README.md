# or_switch_fine4: the OR4, OR5 and OR6 quiet-state switch to 0.0001, and the steps of 1/x

Narrows the switch of OR_n groups (S plus n parties, any one yes is enough) for n = 4, 5, 6 to 0.0001, and tests whether the steps of 1/x per added voter keep shrinking. Hypotheses committed first (`3bdb096a031bede0a7f00fcff1f6209861ae9831`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm((1,)*n, 1, x, 0)`.

- `hypotheses.md` — seven predictions.
- `run.py` — grids of 11 points at step 0.0001 (n = 4: 0.3200…0.3210; n = 5: 0.2910…0.2920; n = 6: 0.2670…0.2680), quiet and target states; n = 4 full-state check at the two bracketing points. `--quick` is the CI check (OR4 at x = 0.3208 and 0.3209, quiet and target); `--write` writes `results/results.json`.
- `posthoc.py` — not pre-registered: bisection of OR4 and OR5 inside the one step to 10⁻⁶, and the steps of 1/x from the bisected values. `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Change after the full run (disclosed): the `--quick` branch was changed from OR3 to OR4 at 0.3208 and 0.3209 so that CI shows the main finding. This does not touch any number in `results.json`.

```sh
python org_frontier/studies/or_switch_fine4/run.py --quick
python org_frontier/studies/or_switch_fine4/run.py --write
python org_frontier/studies/or_switch_fine4/posthoc.py --write
```
