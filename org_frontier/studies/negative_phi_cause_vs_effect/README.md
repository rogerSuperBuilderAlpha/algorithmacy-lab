# negative_phi_cause_vs_effect (FS-32)

Does the #1449 negative-Φ law (cause-side, only in noiselessly unreachable states) hold beyond 3-node triads?
Threshold hubs with 2–4 parties (output and input noise) and 15 four-node forms, η ∈ {0.05, 0.10, 0.20, 0.30}.
Pinned PyPhi `b78d0e342`, at most 2 workers.

- `hypotheses.md` — pre-registered (`d3d0f171`)
- `study.py` — `python org_frontier/studies/negative_phi_cause_vs_effect/study.py --quick` (CI, ~3 s);
  `python org_frontier/studies/negative_phi_cause_vs_effect/study.py --compute --jobs 2 --write` (full, ~4–8 min with 2 workers)
- `results/` — `run_output.txt`, `results.json`
- `FINDINGS.md` — 1535 of 1535 negatives are cause-side and unreachable; no unreachable state is ever positive
