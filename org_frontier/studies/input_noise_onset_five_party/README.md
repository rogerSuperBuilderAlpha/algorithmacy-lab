# input_noise_onset_five_party (FS-39)

Where does the whole-system negative Φ of input-noise threshold hubs start for five voters, and how does the onset move with the number of voters? Follow-up to
#1465, #1460 and #1462 (backlogs). Pinned PyPhi `b78d0e342`, at most 2 workers.

- `hypotheses.md` — pre-registered (`e7bb0059`), with Amendment 1 (`ac07aaa7`) before the rerun
- `study.py` — `python -m org_frontier.studies.input_noise_onset_five_party.study --quick` (CI, ~15 s);
  `python -m org_frontier.studies.input_noise_onset_five_party.study --compute --jobs 2 --write` (full, ~22 min with 2 workers; caches to `results/cache/`, not committed)
- `results/` — `run_output.txt`, `results.json`
- `FINDINGS.md` — onsets: 1of5 0.2916, 2of5 0.4168, (2,1,1,1,1) q2 0.3986, q3 0.4693; the step between voter counts shrinks; self-dual tables never go negative
