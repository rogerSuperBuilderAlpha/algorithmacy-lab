# r3r4_upstep_finder: an up-step-only finder for R3 and R4 at η = 0.03, 0.07, 0.33, 0.49

Prospective test of ε* = 0.5 − η(1−2η)/(4−2η) for R3 = weights (2,1,1) quota 2 and R4 = quota 3, with a finder that only counts upward changes (so the decay down-steps near ε = 0.5 cannot catch it). The finder method was pre-registered. Hypotheses committed first (`d8127f129b4ab7c9927589f686d5256a3e8b40f8`).
Exact IIT 4.0 Φ (PyPhi pin `b78d0e342`), `dummy_party_noise.noisy_tpm(w, q, η, ε)`, whole Φ = largest Φ over reachable states.

- `hypotheses.md` — six predictions, the finder method, a stop-as-written control.
- `run.py` — control (finder at η = 0.25), then the finder at the four η, plus R4 on 20 grid points and the bracket ends per η. `--quick` is the CI check (R3 at η = 0.33, ε = 0.466 and 0.467, around the predicted step); `--write` writes `results/results.json`.
- `posthoc.py` — not pre-registered: all up-steps with the divisor D = η(1−2η)/(0.5−ε) they imply (reads `results/results.json`). `results/posthoc.json`.
- `FINDINGS.md`, `BACKLOG.md`.

Disclosure: the backlog's η = 0.35 was replaced by 0.33 before any run, because 0.35 was one of the seven fitting points. The `--quick` points were chosen after the full run (no result affected).

```sh
python org_frontier/studies/r3r4_upstep_finder/run.py --quick
python org_frontier/studies/r3r4_upstep_finder/run.py --write
python org_frontier/studies/r3r4_upstep_finder/posthoc.py --write
```
