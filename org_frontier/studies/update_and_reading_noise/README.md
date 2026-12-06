# Noise in the learner's update and in the parties' reading, together

Follow-up to `noisy_learner` (update noise g) and `noisy_readers` (reading noise e): both at once. Quota pair (2,1), r = 0.1, "and"
and "or" readers, g ∈ {0, 0.1, 0.2}, e ∈ {0, 0.1, 0.3, 0.5}: 24 cases. Exact IIT 4.0 whole Φ (PyPhi pin `b78d0e342`), the largest
full-group φ over reachable states of the five units.

```
python org_frontier/studies/update_and_reading_noise/run.py --quick   # CI: the three controls only, ~15 s
python org_frontier/studies/update_and_reading_noise/run.py --write   # full run, ~45 s
```

The CI quick check is narrower than the full run: it recomputes only the three controls ("or" g=0.1 e=0 0.0200383; "or" g=0 e=0.1
0.0227622; "and" g=0 e=0.1 0.0104311). The full run stops without scoring if any is off by more than 1e-6 (none was).

**Result: all six predictions held.** "And": any reading noise lifts whole Φ above 0 even with update noise (0.010263 at g = 0.1, e = 0.1)
and more noise lifts it more. "Or": whole Φ falls with g; the product law (combined value ≈ product of the two single-noise ratios)
holds to 1% in the four predicted cells. Post hoc: it fails at e = 0.5 (9% and 19% off).

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [results/results.json](results/results.json), [BACKLOG.md](BACKLOG.md).
