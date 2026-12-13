# input_noise_negative_onset (FS-36)

Where do whole-system negative Φ values first appear in input-noise threshold hubs above η = 0.30, and are they
cause-side or effect-side? 18 hub tables (2–4 parties), η = 0.30…0.50, onsets bisected to 1e-5.
Pinned PyPhi `b78d0e342`, at most 2 workers.

- `hypotheses.md` — pre-registered (`e7ab83c9`)
- `study.py` — `python org_frontier/studies/input_noise_negative_onset/study.py --quick` (CI, ~2 s);
  `python org_frontier/studies/input_noise_negative_onset/study.py --compute --jobs 2 --write` (full, ~13 min with 2 workers)
- `results/` — `run_output.txt`, `results.json`
- `FINDINGS.md` — 280 of 280 input-noise negatives are effect-side, at reachable states, after the S | parties cut takes over
