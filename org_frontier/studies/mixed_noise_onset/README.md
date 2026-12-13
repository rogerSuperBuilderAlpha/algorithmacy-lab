# mixed_noise_onset

Does hub output noise p move the input-noise onset η* where Φ(0…0) first goes negative? Six rules (1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2) at
p ∈ {0, 0.01, 0.05, 0.10}. Prediction from #1476/#1480's onset equation with P1 = p1(η)(1 − p) + (1 − p1(η))p and F = f(1 − p) + (1 − f)p, committed first. Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`.

**Result: yes, earlier, and the corrected equation predicts it.** All 24 PyPhi sign changes fall inside 1e-5 brackets around the prediction; shifts run from −1.1e-5 to
−1.220e-2 (1of4 at p = 0.10). H1–H8 supported (8 of 8). Amendment 1 (window unaligned with the bisection grid) is disclosed in FINDINGS.md.

```
python -m org_frontier.studies.mixed_noise_onset.study --quick              # seconds
python -m org_frontier.studies.mixed_noise_onset.study --compute --jobs 2   # 24 cells, about 1.5 minutes
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-mixed-noise-onset.md`](../../../substack/experiments/2026-12-13-mixed-noise-onset.md).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
