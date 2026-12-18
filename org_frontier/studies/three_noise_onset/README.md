# three_noise_onset

All three noises together: hub output noise p, voter-copy noise q and input noise η. Does the onset η* where Φ(0…0) first goes negative follow the combination of #1484's P1 and F with #1488's c(q, n)? Do the shifts add? Can p and q cancel?
Six rules (1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2), 63 cells: a grid p ∈ {0.05, 0.10} × q ∈ {0.10, 0.30}, controls, single-noise cells, cancelling p*(q) and a no-cancel test. Predictions committed first. Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`.

**Result: the two equations compose with no extra term, the shifts do not add, and cancelling combinations exist.** All 63 PyPhi sign changes fall inside brackets (width ≤ 1e-5) around the prediction; at six predicted p*(q) the onset returns to the no-noise value.
H1–H11 supported (11 of 11). No amendments; one wrong sentence in hypotheses.md is disclosed in FINDINGS.md.

```
python -m org_frontier.studies.three_noise_onset.study --quick              # seconds
python -m org_frontier.studies.three_noise_onset.study --compute --jobs 2   # 63 cells, a few minutes
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-three-noise-onset.md`](../../../substack/experiments/2026-12-13-three-noise-onset.md).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
