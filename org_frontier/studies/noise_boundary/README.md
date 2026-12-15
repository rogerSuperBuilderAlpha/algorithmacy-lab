# noise_boundary

Where does the input-noise onset η* disappear as hub output noise p goes to 0.45–0.499 and voter-copy noise q to 0.40–0.49 together, and where do the effect state or the cut change? Does the p*/q cancellation also exist at q = 0.20?
Six rules (1of2, 1of3, 1of4, 2of4, (2,1,1) q2, (2,1,1,1) q2), 90 bracketed cells and 36 edge values, state 0…0 only. Predictions committed first. Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`.

**Result: it does not disappear inside the square.** The onset exists for every p, q < ½ (all 72 grid cells inside brackets), runs to ½ as q → ½ with the derived slope K = n(2f − 1)/p1′(½) (1, 3, 7, 1, 0.6, 1.6), and barely moves as p → ½; only on the edges p = ½ and q = ½ is Φ = 0 for all η (PyPhi's null SIA).
Effect state and weakest cut are unchanged at all 90 cells. Cancelling p* at q = 0.20: 0.022889 (1of3), 0.001959 (1of4), 0.050326 (2of4), 0.023217 ((2,1,1,1) q2), all confirmed. H1–H12 supported (12 of 12). No amendments.

```
python -m org_frontier.studies.noise_boundary.study --quick              # seconds
python -m org_frontier.studies.noise_boundary.study --compute --jobs 2   # 90 cells + 36 edge values, about 10 minutes
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-noise-boundary.md`](../../../substack/experiments/2026-12-13-noise-boundary.md).

PyPhi pinned at b78d0e342; `graphillion` is an import stub in the run environment (disclosed).
