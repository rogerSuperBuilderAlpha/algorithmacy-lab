# negative_phi_triads (FS-31)

Where the negative system Φ in #1444 (`pair_profile_followups`) and #1448 (`platform_competency_four_node`)
comes from, and how common it is on small triads. Pinned PyPhi `b78d0e342`, single process.

- `hypotheses.md` — pre-registered (`6f3d6e00`)
- `run.py` — `python org_frontier/studies/negative_phi_triads/run.py --quick` (CI, ~3 s); `python org_frontier/studies/negative_phi_triads/run.py --jobs 1 --write` (full, ~13 s)
- `results/` — `run_output.txt`, `results.json`
- `FINDINGS.md` — negatives are cause-side, in noiselessly unreachable states; clamping changes means, not max or cores
