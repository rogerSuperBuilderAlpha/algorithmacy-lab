# sign_aware_edges

The sign-aware edge rule from #1517, registered in advance, and the all-class closed form, tested on fresh points: 21 tables (13 non-symmetric, 8 symmetric; 13 with t(0) = 1), n = 2, 3, 4, f ≤ ½, state 0…0, 351 points. Predictions committed first (`hypotheses.md`, 807ff9e7b). Exact IIT 4.0 Φ, PyPhi pin `b78d0e342`; `graphillion` is an import stub in the run environment (disclosed). `sia` Φ is reported next to the true minimum at every point.

**Result:** the all-class closed form matches PyPhi on every class at every point (φ_c and φ_e, 33,187 class checks on 351 points), and the sign-aware rule (the most cut edges when φ > 0, the fewest when φ < 0) gives the all-cuts minimum at 351 of 351 points: 154 positive, 197 not positive, including 223 points on 13 non-symmetric tables (with the right voter sets) and 215 on 13 tables with t(0) = 1. The pre-registered control (most edges always) is wrong at the 39 points predicted. `sia` equals the all-cuts minimum at all 154 positive points but not at 58 of the 197 non-positive ones (H9 refuted: `sia` is larger than the minimum there). Scores: H1–H8, H10 supported, H9 refuted (9 of 10).

```
python -m org_frontier.studies.sign_aware_edges.study --quick
python -m org_frontier.studies.sign_aware_edges.study --compute --jobs 2
```

Files: [hypotheses.md](hypotheses.md), [FINDINGS.md](FINDINGS.md), [study.py](study.py), [BACKLOG.md](BACKLOG.md), `results/`.
Plain-language post: [`substack/experiments/2026-12-13-sign-aware-edges.md`](../../../substack/experiments/2026-12-13-sign-aware-edges.md).
